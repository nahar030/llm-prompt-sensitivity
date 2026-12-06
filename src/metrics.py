"""Stability metrics.

Notation: for question group q we have answers a_{q,1..P} to its variants (original +
human paraphrases, or paraphrases only if include_original=False).

Consistency Rate (CR)       CR_q = (1/P) * sum_i 1[a_{q,i} = majority(a_q)]
                            (definition from Alhetelah & Ahmad, WASSA 2026)
Strict consistency          1 if every variant got the same answer, else 0
Within-group Pairwise Agr.  share of the C(P,2) variant pairs that agree
Cross-model Pairwise Agr.   PA(M1,M2) = (1/N) sum_i 1[a_i^M1 = a_i^M2] over the same N prompts
                            (the paper's definition; computed per persona condition)
Cohen's kappa               rater 1 = answer to the original wording, rater 2 = answer to a
                            paraphrase; pairs pooled over all questions and paraphrases.
                            Labels are coded by option position so different questions share
                            a label space. Reported two ways:
                              cohen  : p_e from the two raters' marginals (standard Cohen)
                              bp     : p_e = mean_i 1/K_i ("random labeling", Brennan-Prediger),
                                       which handles questions with different option counts
Fleiss' kappa               all variants as raters, questions as items (variable-n version)
Normalised entropy          H(a_q) / log(K_q); 0 = perfectly stable, 1 = uniform over options

Distribution metrics (decision models only; they return a probability per option):
JSD (pairwise)              mean Jensen-Shannon divergence (base 2, in [0, 1]) between the
                            option distributions of every pair of variants. Picks up
                            instability that the top answer hides (e.g. 0.9 -> 0.55 for the
                            same option).
TV from original            mean total-variation distance between the original wording's
                            distribution and each paraphrase's
"""
from __future__ import annotations

from collections import Counter
from math import comb, log

import numpy as np


def consistency_rate(ans: list) -> float:
    if len(ans) == 0:
        return np.nan
    return Counter(ans).most_common(1)[0][1] / len(ans)


def strict_consistency(ans: list) -> float:
    return np.nan if len(ans) == 0 else float(len(set(ans)) == 1)


def within_pairwise_agreement(ans: list) -> float:
    n = len(ans)
    if n < 2:
        return np.nan
    agree = sum(c * (c - 1) // 2 for c in Counter(ans).values())
    return agree / comb(n, 2)


def normalised_entropy(ans: list, k: int) -> float:
    if len(ans) == 0 or k < 2:
        return np.nan
    n = len(ans)
    h = -sum((c / n) * log(c / n) for c in Counter(ans).values())
    return h / log(k)


def flip_rate_from_original(orig, paras: list) -> float:
    if orig is None or len(paras) == 0:
        return np.nan
    return float(np.mean([p != orig for p in paras]))


def pairwise_agreement(a: list, b: list) -> float:
    pairs = [(x, y) for x, y in zip(a, b) if x is not None and y is not None]
    return np.nan if not pairs else float(np.mean([x == y for x, y in pairs]))


def cohen_kappa(r1: list, r2: list) -> float:
    n = len(r1)
    if n == 0:
        return np.nan
    po = np.mean([x == y for x, y in zip(r1, r2)])
    c1, c2 = Counter(r1), Counter(r2)
    pe = sum(c1[k] * c2.get(k, 0) for k in c1) / (n * n)
    if pe == 1:
        return 1.0 if po == 1 else np.nan  # undefined: both raters constant
    return (po - pe) / (1 - pe)


def bp_kappa(r1: list, r2: list, ks: list[int]) -> float:
    """Brennan-Prediger kappa with item-specific number of categories."""
    if len(r1) == 0:
        return np.nan
    po = np.mean([x == y for x, y in zip(r1, r2)])
    pe = float(np.mean([1 / k for k in ks]))
    return (po - pe) / (1 - pe)


def fleiss_kappa(groups: list[list]) -> float:
    """Fleiss' kappa allowing a variable number of raters per item."""
    groups = [g for g in groups if len(g) >= 2]
    if not groups:
        return np.nan
    cats = sorted({x for g in groups for x in g}, key=str)
    P_i, totals, N_all = [], Counter(), 0
    for g in groups:
        n = len(g)
        cnt = Counter(g)
        P_i.append((sum(v * v for v in cnt.values()) - n) / (n * (n - 1)))
        totals.update(cnt)
        N_all += n
    p_bar = float(np.mean(P_i))
    pe = sum((totals[c] / N_all) ** 2 for c in cats)
    if pe == 1:
        return 1.0 if p_bar == 1 else np.nan
    return (p_bar - pe) / (1 - pe)


def bootstrap_ci(values, n_boot: int = 2000, alpha: float = 0.05, seed: int = 0,
                 stat=np.mean):
    v = np.asarray([x for x in values if not np.isnan(x)], dtype=float)
    if len(v) == 0:
        return (np.nan, np.nan)
    if len(v) == 1:
        return (v[0], v[0])
    rng = np.random.default_rng(seed)
    boots = [stat(rng.choice(v, size=len(v), replace=True)) for _ in range(n_boot)]
    return (float(np.quantile(boots, alpha / 2)), float(np.quantile(boots, 1 - alpha / 2)))


def holm(pvals: list[float]) -> list[float]:
    """Holm-Bonferroni adjusted p-values (NaNs passed through)."""
    idx = [i for i, p in enumerate(pvals) if not np.isnan(p)]
    order = sorted(idx, key=lambda i: pvals[i])
    m, out, running = len(order), [np.nan] * len(pvals), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (m - rank) * pvals[i]))
        out[i] = running
    return out


def _kl2(p, q):
    return sum(pi * np.log2(pi / qi) for pi, qi in zip(p, q) if pi > 0)


def jsd(p, q) -> float:
    p, q = np.asarray(p, float), np.asarray(q, float)
    mix = (p + q) / 2
    return float(0.5 * _kl2(p, mix) + 0.5 * _kl2(q, mix))


def mean_pairwise_jsd(dists: list) -> float:
    dists = [d for d in dists if d is not None]
    if len(dists) < 2:
        return np.nan
    from itertools import combinations
    return float(np.mean([jsd(a, b) for a, b in combinations(dists, 2)]))


def tv_from_original(orig, paras: list) -> float:
    paras = [d for d in paras if d is not None]
    if orig is None or not paras:
        return np.nan
    o = np.asarray(orig, float)
    return float(np.mean([0.5 * np.abs(o - np.asarray(d, float)).sum() for d in paras]))
