"""RQ1 / RQ2 analysis on parsed responses.

Input: one row per (model, persona, qid, variant) with a parsed `label_code`
(option position as a string, or __INVALID__ / __REFUSAL__).
"""
from __future__ import annotations

from itertools import combinations

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

from . import metrics as M
from .parsing import INVALID, REFUSAL


def apply_invalid_policy(df: pd.DataFrame, policy: str) -> pd.DataFrame:
    """'category': invalid/refusal count as answers (a refusal on one wording but not
    another IS an inconsistency).  'drop': exclude them before computing metrics."""
    df = df.copy()
    df["is_invalid"] = df["label_code"].isin([INVALID, REFUSAL])
    if policy == "drop":
        df = df[~df["is_invalid"]]
    return df


# ---------------------------------------------------------------- per question group
def group_metrics(df: pd.DataFrame, include_original: bool = True) -> pd.DataFrame:
    rows = []
    for (model, persona, qid), g in df.groupby(["model", "persona", "qid"], sort=False):
        k = len(g["options"].iloc[0])
        orig = g.loc[g.is_original, "label_code"]
        orig = orig.iloc[0] if len(orig) else None
        paras = g.loc[~g.is_original, "label_code"].tolist()
        ans = ([orig] if include_original and orig is not None else []) + paras
        has_p = "probs" in g and g["probs"].notna().all() and len(g)
        if has_p:
            orig_p = g.loc[g.is_original, "probs"]
            orig_p = orig_p.iloc[0] if len(orig_p) else None
            para_p = g.loc[~g.is_original, "probs"].tolist()
            dists = ([orig_p] if include_original and orig_p is not None else []) + para_p
        rows.append(dict(
            model=model, persona=persona, qid=qid,
            model_type=g["model_type"].iloc[0] if "model_type" in g else "generative",
            persona_specificity=g["persona_specificity"].iloc[0],
            JSD=M.mean_pairwise_jsd(dists) if has_p else np.nan,
            TV_from_orig=M.tv_from_original(orig_p, para_p) if has_p else np.nan,
            n_variants=len(ans), n_options=k,
            majority=pd.Series(ans).mode().iloc[0] if ans else None,
            CR=M.consistency_rate(ans), strict=M.strict_consistency(ans),
            PA_within=M.within_pairwise_agreement(ans),
            entropy=M.normalised_entropy(ans, k),
            flip_from_orig=M.flip_rate_from_original(orig, paras),
            n_invalid=int(g["is_invalid"].sum()),
        ))
    return pd.DataFrame(rows)


def _kappa_pairs(g: pd.DataFrame):
    """Original-vs-paraphrase rater pairs pooled across questions."""
    r1, r2, ks = [], [], []
    for _, q in g.groupby("qid"):
        o = q.loc[q.is_original, "label_code"]
        if not len(o):
            continue
        for p in q.loc[~q.is_original, "label_code"]:
            r1.append(o.iloc[0]); r2.append(p); ks.append(len(q["options"].iloc[0]))
    return r1, r2, ks


# ---------------------------------------------------------------- RQ1 summary
def summary_table(df: pd.DataFrame, gm: pd.DataFrame, n_boot: int, seed: int) -> pd.DataFrame:
    rows = []
    for (model, persona), g in gm.groupby(["model", "persona"], sort=False):
        raw = df[(df.model == model) & (df.persona == persona)]
        r1, r2, ks = _kappa_pairs(raw)
        lo, hi = M.bootstrap_ci(g.CR.values, n_boot=n_boot, seed=seed)
        groups = [q.label_code.tolist() for _, q in raw.groupby("qid")]
        rows.append(dict(
            model=model, model_type=g.model_type.iloc[0], persona=persona,
            persona_specificity=g.persona_specificity.iloc[0], n_questions=len(g), CR_mean=g.CR.mean(), CR_ci_low=lo, CR_ci_high=hi,
            strict_rate=g.strict.mean(), PA_within=g.PA_within.mean(),
            entropy=g.entropy.mean(), flip_from_orig=g.flip_from_orig.mean(),
            kappa_cohen=M.cohen_kappa(r1, r2), kappa_bp=M.bp_kappa(r1, r2, ks),
            kappa_fleiss=M.fleiss_kappa(groups), n_kappa_pairs=len(r1),
            invalid_rate=raw.is_invalid.mean(),
            JSD=g.JSD.mean(), TV_from_orig=g.TV_from_orig.mean(),
        ))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- RQ2 persona effects
def persona_effects(df: pd.DataFrame, gm: pd.DataFrame, baseline: str,
                    n_boot: int, seed: int) -> pd.DataFrame:
    """Paired (by question) comparison of each persona with the no-persona baseline."""
    rows = []
    for model, gmod in gm.groupby("model", sort=False):
        base = gmod[gmod.persona == baseline].set_index("qid")
        if base.empty:
            continue
        for persona, gp in gmod[gmod.persona != baseline].groupby("persona", sort=False):
            gp = gp.set_index("qid")
            common = base.index.intersection(gp.index)
            d_cr = (gp.loc[common, "CR"] - base.loc[common, "CR"]).values
            d_ent = (gp.loc[common, "entropy"] - base.loc[common, "entropy"]).values
            try:
                p = wilcoxon(d_cr, zero_method="zsplit").pvalue if np.any(d_cr != 0) else 1.0
            except ValueError:
                p = np.nan
            lo, hi = M.bootstrap_ci(d_cr, n_boot=n_boot, seed=seed)
            # answer shift: same prompt wording, persona vs no persona
            a = df[(df.model == model) & (df.persona == persona)].set_index(["qid", "variant"])
            b = df[(df.model == model) & (df.persona == baseline)].set_index(["qid", "variant"])
            idx = a.index.intersection(b.index)
            shift = 1 - M.pairwise_agreement(a.loc[idx, "label_code"].tolist(),
                                             b.loc[idx, "label_code"].tolist())
            maj_shift = float(np.mean(gp.loc[common, "majority"] != base.loc[common, "majority"]))
            n_up, n_down = int((d_cr > 0).sum()), int((d_cr < 0).sum())
            mean_d = float(np.mean(d_cr)) if len(d_cr) else np.nan
            rows.append(dict(
                model=model, model_type=gp.model_type.iloc[0], persona=persona,
                persona_specificity=gp.persona_specificity.iloc[0],
                n_questions=len(common), CR_persona=gp.loc[common, "CR"].mean(),
                CR_baseline=base.loc[common, "CR"].mean(), delta_CR=mean_d,
                delta_CR_ci_low=lo, delta_CR_ci_high=hi, delta_entropy=float(np.mean(d_ent)),
                q_more_stable=n_up, q_less_stable=n_down, wilcoxon_p=p,
                answer_shift_rate=shift, majority_shift_rate=maj_shift,
                effect=("stabilises" if mean_d > 0 else "amplifies" if mean_d < 0 else "none"),
            ))
    out = pd.DataFrame(rows)
    if not out.empty:
        out["wilcoxon_p_holm"] = M.holm(out.wilcoxon_p.tolist())
    return out


def specificity_effects(effects: pd.DataFrame) -> pd.DataFrame:
    """RQ2b: do loosely-defined personas destabilise more than specific ones?"""
    if effects.empty:
        return effects
    return (effects.groupby(["model", "persona_specificity"], sort=False)
            .agg(n_personas=("persona", "nunique"), delta_CR=("delta_CR", "mean"),
                 answer_shift_rate=("answer_shift_rate", "mean"))
            .reset_index())


# ---------------------------------------------------------------- cross-model agreement
def cross_model_pa(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    models = df.model.unique().tolist()
    for persona, g in df.groupby("persona", sort=False):
        piv = g.pivot_table(index=["qid", "variant"], columns="model", values="label_code",
                            aggfunc="first")
        for m1, m2 in combinations(models, 2):
            if m1 in piv and m2 in piv:
                sub = piv[[m1, m2]].dropna()
                rows.append(dict(persona=persona, model_1=m1, model_2=m2, n_prompts=len(sub),
                                 PA=M.pairwise_agreement(sub[m1].tolist(), sub[m2].tolist())))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- diagnostics
def question_sensitivity(gm: pd.DataFrame) -> pd.DataFrame:
    """Which questions are unstable across models/personas (useful for discussion)."""
    return (gm.groupby("qid").agg(CR_mean=("CR", "mean"), strict_rate=("strict", "mean"),
                                  entropy=("entropy", "mean"))
            .sort_values("CR_mean").reset_index())


def paraphrase_diagnostics(df: pd.DataFrame) -> pd.DataFrame:
    """Flip rate of each paraphrase vs. its original across all models x personas.
    A paraphrase that flips nearly everywhere may not be semantically equivalent:
    worth a second look by the human paraphrasers."""
    o = df[df.is_original][["model", "persona", "qid", "label_code"]].rename(
        columns={"label_code": "orig"})
    p = df[~df.is_original].merge(o, on=["model", "persona", "qid"])
    p["flip"] = p.label_code != p.orig
    return (p.groupby(["qid", "variant"]).agg(flip_rate=("flip", "mean"), n=("flip", "size"))
            .sort_values("flip_rate", ascending=False).reset_index())


# ---------------------------------------------------------------- RQ3 model types
def model_type_comparison(summary: pd.DataFrame, effects: pd.DataFrame,
                          n_boot: int, seed: int) -> pd.DataFrame:
    """Decision vs. generative (tool/thinking) models. The unit is the model: each
    model contributes one CR per persona, and CIs are bootstrapped over models."""
    rows = []
    for (mtype, persona), g in summary.groupby(["model_type", "persona"], sort=False):
        lo, hi = M.bootstrap_ci(g.CR_mean.values, n_boot=n_boot, seed=seed)
        e = effects[(effects.model_type == mtype) & (effects.persona == persona)] \
            if not effects.empty else effects
        rows.append(dict(model_type=mtype, persona=persona, n_models=len(g),
                         CR_mean=g.CR_mean.mean(), CR_ci_low=lo, CR_ci_high=hi,
                         strict_rate=g.strict_rate.mean(), kappa_bp=g.kappa_bp.mean(),
                         delta_CR=e.delta_CR.mean() if len(e) else np.nan,
                         answer_shift_rate=e.answer_shift_rate.mean() if len(e) else np.nan,
                         invalid_rate=g.invalid_rate.mean()))
    return pd.DataFrame(rows)


def model_type_test(summary: pd.DataFrame, baseline: str) -> pd.DataFrame:
    """Mann-Whitney U on per-model CR (decision vs generative), per persona."""
    from scipy.stats import mannwhitneyu
    rows = []
    for persona, g in summary.groupby("persona", sort=False):
        d = g[g.model_type == "decision"].CR_mean.dropna()
        c = g[g.model_type == "generative"].CR_mean.dropna()
        if len(d) >= 2 and len(c) >= 2:
            p = mannwhitneyu(d, c, alternative="two-sided").pvalue
        else:
            p = np.nan
        rows.append(dict(persona=persona, n_decision=len(d), n_generative=len(c),
                         CR_decision=d.mean() if len(d) else np.nan,
                         CR_generative=c.mean() if len(c) else np.nan,
                         difference=(d.mean() - c.mean()) if len(d) and len(c) else np.nan,
                         mannwhitney_p=p))
    out = pd.DataFrame(rows)
    if not out.empty:
        out["mannwhitney_p_holm"] = M.holm(out.mannwhitney_p.tolist())
    return out
