"""
RoBERTa sentiment check: did human paraphrasing shift the sentiment of the questions?

Model: siebert/sentiment-roberta-large-english (binary: POSITIVE / NEGATIVE).
Each question gets a continuous score = P(positive) - P(negative), in [-1, 1],
plus a label (positive / negative).

For every question, scores the original ("Modified" column) and each paraphrase,
then reports:
  - per-question scores, shifts (paraphrase - original), and label flips
  - per-paraphrase summary: mean/median shift, mean |shift|, % label flips
  - Wilcoxon signed-rank test (each paraphrase vs. original, paired),
    with Holm-corrected p-values
  - Friedman test across all versions (original + paraphrases)

Usage:
  pip install transformers torch pandas scipy openpyxl
  Edit the settings below, then run:  python roberta_paraphrase_sentiment.py

Runs on GPU (CUDA), Apple Silicon (MPS) or CPU, whichever is available.
"""

import sys
from pathlib import Path

import pandas as pd
import torch
from scipy.stats import friedmanchisquare, wilcoxon
from transformers import pipeline

# ---------------- Settings ----------------
INPUT_FILE = "data/questions.csv"          # .csv or .xlsx
ORIGINAL_COL = "Modified"             # column with the original question
PARAPHRASE_COLS = ["Paraphrase Version 1", "Paraphrase Version 2", "Paraphrase Version 3"]              # e.g. ["Paraphrase 1", "Paraphrase 2", "Paraphrase 3"];
                                      # None = every column whose name contains "para"
SOURCE_COL = "Modified"               # e.g. "Source" for a per-source breakdown; None = skip
BATCH_SIZE = 32
OUT_PREFIX = "roberta_results"        # output files: <prefix>_per_question.csv, <prefix>_summary.csv
MODEL = "siebert/sentiment-roberta-large-english"
# -------------------------------------------


def load(path):
    p = Path(path)
    if p.suffix.lower() in (".xlsx", ".xls"):
        return pd.read_excel(p)
    return pd.read_csv(p)


def device():
    if torch.cuda.is_available():
        return 0
    if torch.backends.mps.is_available():
        return "mps"
    return -1


def holm(pvals):
    """Holm-Bonferroni correction; NaNs are left as NaN."""
    idx = [i for i, p in enumerate(pvals) if p == p]
    order = sorted(idx, key=lambda i: pvals[i])
    m, out, running = len(order), [float("nan")] * len(pvals), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (m - rank) * pvals[i]))
        out[i] = running
    return out


def main():
    df = load(INPUT_FILE)
    if ORIGINAL_COL not in df.columns:
        sys.exit(f"Column '{ORIGINAL_COL}' not found. Columns: {list(df.columns)}")
    paras = PARAPHRASE_COLS or [c for c in df.columns if "para" in str(c).lower()]
    if not paras:
        sys.exit("No paraphrase columns found; set PARAPHRASE_COLS.")
    versions = [ORIGINAL_COL] + paras
    df = df.dropna(subset=versions).reset_index(drop=True)
    print(f"Original: {ORIGINAL_COL}\nParaphrases: {paras}\nQuestions: {len(df)}\n")

    clf = pipeline("sentiment-analysis", model=MODEL, device=device(),
                   top_k=None, truncation=True)

    out = df.copy()
    for col in versions:
        texts = df[col].astype(str).tolist()
        preds = clf(texts, batch_size=BATCH_SIZE)
        p_pos = [next(d["score"] for d in pr if d["label"].upper() == "POSITIVE") for pr in preds]
        out[f"{col}__p_positive"] = p_pos
        out[f"{col}__score"] = [2 * p - 1 for p in p_pos]  # P(pos) - P(neg)
        out[f"{col}__label"] = ["positive" if p >= 0.5 else "negative" for p in p_pos]
    orig = out[f"{ORIGINAL_COL}__score"]
    for col in paras:
        out[f"{col}__shift"] = out[f"{col}__score"] - orig
        out[f"{col}__label_flipped"] = out[f"{col}__label"] != out[f"{ORIGINAL_COL}__label"]

    def summarize(sub, group="all"):
        rows = []
        oc = sub[f"{ORIGINAL_COL}__score"]
        for col in paras:
            pc, sh = sub[f"{col}__score"], sub[f"{col}__shift"]
            p = wilcoxon(pc, oc).pvalue if (sh != 0).any() else float("nan")
            rows.append({
                "group": group, "paraphrase": col, "n": len(sub),
                "mean_original": oc.mean(), "mean_paraphrase": pc.mean(),
                "mean_shift": sh.mean(), "median_shift": sh.median(),
                "mean_abs_shift": sh.abs().mean(),
                "pct_label_flip": 100 * sub[f"{col}__label_flipped"].mean(),
                "wilcoxon_p": p,
            })
        return rows

    rows = summarize(out)
    if SOURCE_COL and SOURCE_COL in out.columns:
        for g, sub in out.groupby(SOURCE_COL):
            if len(sub) >= 5:
                rows += summarize(sub, str(g))
    summary = pd.DataFrame(rows)
    summary["wilcoxon_p_holm"] = float("nan")
    for g, idx in summary.groupby("group").groups.items():
        summary.loc[idx, "wilcoxon_p_holm"] = holm(summary.loc[idx, "wilcoxon_p"].tolist())

    fr = friedmanchisquare(*[out[f"{c}__score"] for c in versions])

    out.to_csv(f"{OUT_PREFIX}_per_question.csv", index=False)
    summary.to_csv(f"{OUT_PREFIX}_summary.csv", index=False)

    pd.set_option("display.width", 220)
    print(summary.round(4).to_string(index=False))
    print(f"\nFriedman test across {len(versions)} versions: "
          f"chi2 = {fr.statistic:.3f}, p = {fr.pvalue:.4g}")
    print(f"\nSaved: {OUT_PREFIX}_per_question.csv, {OUT_PREFIX}_summary.csv")


if __name__ == "__main__":
    main()