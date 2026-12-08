#!/usr/bin/env python3
"""Persona x paraphrase consistency pipeline.

  python run_pipeline.py --mock                 # offline dry run with synthetic models
  python run_pipeline.py                        # query enabled models, then analyse
  python run_pipeline.py --stage query          # only collect responses
  python run_pipeline.py --stage analyze        # only (re)analyse cached responses
  python run_pipeline.py --only qwen3.8-27b     # query just one model (then --stage analyze)

Stages: load -> build prompts -> query (cached) -> parse -> metrics -> report
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import pandas as pd
import yaml

from src import analysis as A
from src import plots
from src.clients import ResponseCache, make_client
from src.data import load_questions
from src.parsing import INVALID, REFUSAL, parse_answer
from src.prompts import build_prompt_table


def log(msg):
    print(msg, file=sys.stderr, flush=True)


def query_stage(cfg, prompts, models, out: Path, offline: bool = False) -> pd.DataFrame:
    """Query each model (or, if offline, only read the cache: models/prompts with no
    cached reply are skipped). A model that fails to start (not installed, cloud model
    without sign-in or credits, ...) is reported and skipped; the others still run."""
    cache = ResponseCache(out / "responses_cache.jsonl")
    rows, failed, timing = [], [], []
    for mcfg in models:
        client = make_client(mcfg, cfg["settings"])
        todo, missing = len(prompts), 0
        if not offline:
            done_already = sum(cache.get(ResponseCache.key(client.cache_parts(p))) is not None
                               for p in prompts)
            log(f"[query] {client.name} ({client.model_type}): {todo} prompts, "
                f"{done_already} already saved, {todo - done_already} to go")
        t0, n_new, n_unsaved = time.time(), 0, 0
        try:
            for i, p in enumerate(prompts, 1):
                k = ResponseCache.key(client.cache_parts(p))
                hit = cache.get(k)
                if hit is None and offline:
                    missing += 1
                    continue
                if hit is None:
                    if n_new == 0:
                        log(f"[query] {client.name}: loading model and sending first "
                            "prompt (a large model can take a minute or two to load)...")
                    hit = {"model": client.name, **client.run(p)}
                    if n_new == 0:
                        log(f"[query] {client.name}: first answer received after "
                            f"{time.time() - t0:.0f} s")
                    # an empty or cut-off reply is NOT saved, so a later run asks again
                    # (e.g. after raising max_tokens); it still counts as invalid now
                    if hit.get("truncated") or not str(hit.get("reply", "")).strip():
                        n_unsaved += 1
                    else:
                        cache.put(k, hit)
                    n_new += 1
                rows.append({**p, "model": client.name, "model_type": client.model_type,
                             "reply": hit["reply"], "thinking": hit.get("thinking", ""),
                             "probs": hit.get("probs"), "confidence": hit.get("confidence")})
                if (i % 10 == 0 or i == todo) and not offline:
                    el = time.time() - t0
                    eta = (el / n_new) * (todo - i) if n_new else 0
                    log(f"  {i}/{todo}  ({el / max(n_new, 1):.2f} s/call, "
                        f"~{eta / 60:.0f} min left for this model)")
        except RuntimeError as e:
            failed.append(client.name)
            log(f"[query] SKIPPING {client.name}: {e}")
            continue
        finally:
            # free GPU memory before the next model loads
            if not offline and hasattr(client, "unload"):
                ok = client.unload()
                if not ok:
                    log(f"[query] note: could not unload {client.name}; Ollama will "
                        "free it when the next model needs the memory")
        if not offline and n_unsaved:
            log(f"[query] WARNING {client.name}: {n_unsaved}/{n_new} replies were empty or "
                "cut off by the token limit and were not saved; they will be asked again "
                "on the next run. Usually the model is reasoning: see check_thinking.py.")
        if not offline and n_new:
            el = time.time() - t0
            log(f"[time] {client.name}: {n_new} new calls in {el / 60:.1f} min "
                f"({el / n_new:.2f} s/call, includes model loading)")
            timing.append((client.name, n_new, el))
        if offline and 0 < missing < todo:
            log(f"[analyze] WARNING {client.name}: {missing}/{todo} prompts have no cached "
                f"reply; finish its query run before trusting its numbers")
    if timing:
        pd.DataFrame(timing, columns=["model", "new_calls", "seconds"]).assign(
            s_per_call=lambda d: d.seconds / d.new_calls).to_csv(
            out / "timing.csv", mode="a", index=False,
            header=not (out / "timing.csv").exists())
    if failed and not offline:
        log(f"[query] models skipped: {', '.join(failed)} (cached replies so far are kept; "
            "fix the issue and re-run to resume)")
    return pd.DataFrame(rows)


def _for_csv(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop(columns=[c for c in ("system", "user", "state") if c in df.columns])
    return df.assign(options=df.options.map(json.dumps),
                     probs=df.probs.map(lambda x: json.dumps(x) if x is not None else ""))


def parse_stage(resp: pd.DataFrame) -> pd.DataFrame:
    labels = [parse_answer(r, o) for r, o in zip(resp.reply, resp.options)]
    resp = resp.copy()
    resp["label"] = [l for l, _ in labels]
    resp["parse_method"] = [m for _, m in labels]
    resp["label_code"] = [
        l if l in (INVALID, REFUSAL) else str(o.index(l))
        for l, o in zip(resp.label, resp.options)
    ]
    return resp


def fmt(df: pd.DataFrame, cols=None) -> str:
    d = df if cols is None else df[cols]
    return d.to_markdown(index=False, floatfmt=".3f") if not d.empty else "_(none)_"


def write_report(out, warnings, qs, summary, effects, spec, xpa, qsens, pdiag, resp, mock,
                 type_cmp, type_test):
    lines = ["# Persona x paraphrase consistency: results\n"]
    if mock:
        lines.append("> **DRY RUN: synthetic mock models. These numbers are not results.**\n")
    nq = qs.qid.nunique()
    npara = qs[~qs.is_original].groupby("qid").size()
    lines += [f"- Questions: **{nq}**; paraphrases per question: "
              f"{npara.min()}-{npara.max()} (mean {npara.mean():.1f})",
              f"- Models: {', '.join(f'{m} ({t})' for m, t in resp[['model', 'model_type']].drop_duplicates().itertuples(index=False))}",
              f"- Personas: {', '.join(resp.persona.unique())}",
              f"- Total model calls: {len(resp)}; invalid/refusal rate: "
              f"{resp.label_code.isin([INVALID, REFUSAL]).mean():.1%}\n"]
    if nq < 30:
        lines.append(f"> With only {nq} questions, CIs are wide and kappa is unstable; "
                     "treat results as a pilot.\n")
    if warnings:
        lines += ["### Data warnings", *[f"- {w}" for w in warnings], ""]
    lines += ["## RQ1 - Consistency per model and persona",
              fmt(summary, ["model", "model_type", "persona", "n_questions", "CR_mean",
                            "CR_ci_low", "CR_ci_high", "strict_rate", "PA_within",
                            "kappa_cohen", "kappa_bp", "kappa_fleiss", "JSD",
                            "invalid_rate"]),
              "\nJSD = mean Jensen-Shannon divergence between the option probabilities of "
              "paraphrases (decision models only; 0 = identical distributions).\n",
              "\n![CR heatmap](fig_cr_heatmap.png)\n",
              "## RQ2 - Does a persona stabilise or amplify sensitivity?",
              "ΔCR = CR(persona) − CR(no persona), paired by question. "
              "Positive = more stable with the persona.\n",
              fmt(effects, ["model", "model_type", "persona", "persona_specificity", "delta_CR",
                            "delta_CR_ci_low", "delta_CR_ci_high", "q_more_stable",
                            "q_less_stable", "wilcoxon_p_holm", "answer_shift_rate",
                            "majority_shift_rate", "effect"]) if not effects.empty else "_(none)_",
              "\n![Delta CR](fig_delta_cr_heatmap.png)\n",
              "### RQ2b - Loose vs. specific personas",
              fmt(spec) if not spec.empty else "_(none)_",
              "\n## RQ3 - Decision models vs. generative (tool/thinking) models",
              "Each model contributes one CR per persona; CIs are over models.\n",
              fmt(type_cmp) if not type_cmp.empty else "_(none)_",
              "\nMann-Whitney U test on per-model CR, per persona (Holm-corrected):\n",
              fmt(type_test) if not type_test.empty else "_(needs ≥2 models of each type)_",
              "\n![Model types](fig_model_types.png)\n",
              "\n## Cross-model pairwise agreement (PA)",
              fmt(xpa.pivot_table(index=["model_1", "model_2"], columns="persona",
                                  values="PA").reset_index()) if not xpa.empty else
              "_(needs ≥2 models)_",
              "\n## Diagnostics",
              "### Least stable questions", fmt(qsens.head(10)),
              "\n### Paraphrases that flip most often vs. their original",
              "High flip rates across all models may mean the paraphrase changed the meaning.\n",
              fmt(pdiag.head(10)),
              "\n### Parse methods", fmt(resp.parse_method.value_counts().rename_axis("method")
                                         .reset_index(name="n")), ""]
    (out / "report.md").write_text("\n".join(lines))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config.yaml")
    ap.add_argument("--data", help="override data.path")
    ap.add_argument("--mock", action="store_true", help="use synthetic mock models")
    ap.add_argument("--stage", choices=["all", "query", "analyze"], default="all")
    ap.add_argument("--only", nargs="+", metavar="NAME",
                    help="run only these model names from the config (e.g. --only gpt-oss-20b)")
    args = ap.parse_args()

    cfg = yaml.safe_load(Path(args.config).read_text())
    st = cfg["settings"]
    out = Path(st.get("output_dir", "outputs")) / ("mock" if args.mock else "real")
    out.mkdir(parents=True, exist_ok=True)

    qs, warnings = load_questions(args.data or cfg["data"]["path"],
                                  cfg["data"].get("exclude_options"),
                                  cfg["data"].get("min_paraphrases", 1))
    for w in warnings:
        log(f"[data] {w}")
    qs.assign(options=qs.options.map(json.dumps)).to_csv(out / "questions_long.csv", index=False)
    log(f"[data] {qs.qid.nunique()} questions, {len(qs)} variants")

    personas = cfg["personas"]
    prompts = build_prompt_table(qs, personas)
    models = cfg["mock_models"] if args.mock else [m for m in cfg["models"] if m.get("enabled")]
    if args.only:
        models = [m for m in (cfg["mock_models"] if args.mock else cfg["models"])
                  if m["name"] in args.only]
    if not models and args.stage != "analyze":
        sys.exit("No models enabled: set enabled: true in config.yaml or use --mock")

    if args.stage in ("all", "query"):
        query_stage(cfg, prompts, models, out)
        if args.stage == "query":
            log("[query] done. Run with --stage analyze once all models are collected.")
            return
    # analysis always uses every configured model that has cached replies, so models
    # can be collected one at a time (--only) and analysed together afterwards
    all_models = cfg["mock_models"] if args.mock else cfg["models"]
    resp = query_stage(cfg, prompts, all_models, out, offline=True)
    if resp.empty:
        sys.exit("No cached responses found. Run the query stage first.")
    log(f"[analyze] models with cached replies: {', '.join(resp.model.unique())}")
    _for_csv(resp).to_csv(out / "responses_raw.csv", index=False)

    resp = parse_stage(resp)
    _for_csv(resp).to_csv(out / "responses_parsed.csv", index=False)
    resp[resp.parse_method.isin(["fuzzy", "ambiguous", "no_match", "refusal", "empty"])][
        ["model", "persona", "qid", "variant", "reply", "label", "parse_method"]
    ].to_csv(out / "parse_audit.csv", index=False)

    df = A.apply_invalid_policy(resp, st.get("invalid_policy", "category"))
    gm = A.group_metrics(df, st.get("include_original_in_CR", True))
    summary = A.summary_table(df, gm, st["bootstrap"], st["seed"])
    effects = A.persona_effects(df, gm, st["baseline_persona"], st["bootstrap"], st["seed"])
    spec = A.specificity_effects(effects)
    xpa = A.cross_model_pa(df)
    qsens, pdiag = A.question_sensitivity(gm), A.paraphrase_diagnostics(df)
    type_cmp = A.model_type_comparison(summary, effects, st["bootstrap"], st["seed"])
    type_test = A.model_type_test(summary, st["baseline_persona"])

    for name, t in dict(group_metrics=gm, rq1_summary=summary, rq2_persona_effects=effects,
                        rq2_specificity=spec, cross_model_pa=xpa,
                        question_sensitivity=qsens, paraphrase_diagnostics=pdiag,
                        rq3_model_types=type_cmp, rq3_model_type_test=type_test).items():
        t.to_csv(out / f"{name}.csv", index=False)

    plots.cr_heatmap(summary, [p["id"] for p in personas], out / "fig_cr_heatmap.png")
    plots.model_type_bars(type_cmp, [p["id"] for p in personas], out / "fig_model_types.png")
    plots.delta_cr_heatmap(effects, out / "fig_delta_cr_heatmap.png")
    write_report(out, warnings, qs, summary, effects, spec, xpa, qsens, pdiag, resp, args.mock,
                 type_cmp, type_test)
    log(f"[done] results in {out}/ (start with report.md)")


if __name__ == "__main__":
    try:
        main()
    except RuntimeError as e:  # setup problems (Ollama not running, model not pulled, ...)
        sys.exit(f"ERROR: {e}")
