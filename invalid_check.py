"""Split invalid answers into explicit refusals vs. replies that matched no option.

Reads outputs/real/responses_parsed.csv (written by `run_pipeline.py --stage analyze`).
Run it from PyCharm (Run button) or `python invalid_breakdown.py`; no arguments.

Outputs (in OUT_DIR):
  invalid_breakdown.csv   one row per model x persona: counts and rates of each invalid type
  invalid_overview.csv    one row per model: invalid, refusal, no-match and ambiguous rates
  invalid_examples.csv    a few example replies of each invalid type, for every model
and prints an overview table plus a per-persona table for each model.
"""
from pathlib import Path

import pandas as pd

# ---------------------------------------------------------------- settings
HERE = Path(__file__).resolve().parent
PARSED = HERE / "outputs" / "real" / "responses_parsed.csv"
OUT_DIR = HERE / "outputs" / "real"
N_EXAMPLES = 5                    # example replies per model and invalid type

INVALID = ["refusal", "no_match", "ambiguous", "empty"]
PERSONA_ORDER = ["none", "self", "economist", "conservative_economist",
                 "business_person", "healthcare_provider"]

# ---------------------------------------------------------------- load
df = pd.read_csv(PARSED)
df = df[df.model_type == "generative"]          # decision models never give invalid answers

counts = (df.assign(parse_method=df.parse_method.where(df.parse_method.isin(INVALID), "valid"))
            .groupby(["model", "persona", "parse_method"]).size()
            .unstack(fill_value=0))
for c in INVALID + ["valid"]:
    if c not in counts:
        counts[c] = 0
counts["n"] = counts[INVALID + ["valid"]].sum(axis=1)
counts["invalid"] = counts[INVALID].sum(axis=1)
counts["invalid_rate"] = counts.invalid / counts.n
counts["refusal_rate"] = counts.refusal / counts.n
counts["refusal_share_of_invalid"] = (counts.refusal / counts.invalid).where(counts.invalid > 0)

OUT_DIR.mkdir(parents=True, exist_ok=True)
counts.reset_index().to_csv(OUT_DIR / "invalid_breakdown.csv", index=False)

# ---------------------------------------------------------------- summary for every model
models = sorted(counts.index.get_level_values("model").unique())
pd.set_option("display.width", 200)

# 1) per-model totals over all six persona conditions
tot = counts.groupby(level="model")[INVALID + ["n"]].sum()
tot["invalid"] = tot[INVALID].sum(axis=1)
overview = pd.DataFrame({
    "answers": tot.n,
    "invalid %": (tot.invalid / tot.n * 100).round(2),
    "refusal %": (tot.refusal / tot.n * 100).round(2),
    "no match %": (tot.no_match / tot.n * 100).round(2),
    "ambiguous %": (tot.ambiguous / tot.n * 100).round(2),
    "refusals as share of invalid %": (tot.refusal / tot.invalid * 100).round(0),
}).sort_values("invalid %", ascending=False)
print("\nAll generative models, over all six persona conditions\n")
print(overview.to_string())
overview.to_csv(OUT_DIR / "invalid_overview.csv")

# 2) per persona, for each model: invalid % and refusal %
for m in overview.index:
    if tot.loc[m, "invalid"] == 0:
        print(f"\n{m}: no invalid answers")
        continue
    f = counts.loc[m].reindex(PERSONA_ORDER)
    t = pd.DataFrame({
        "invalid %": (f.invalid_rate * 100).round(1),
        "refusal %": (f.refusal_rate * 100).round(1),
        "no match %": (f.no_match / f.n * 100).round(1),
        "ambiguous %": (f.ambiguous / f.n * 100).round(1),
    })
    print(f"\n{m}: by persona\n")
    print(t.to_string())

allm = counts[INVALID].sum()
print(f"\nAll generative models together: {int(allm.sum())} invalid answers, "
      f"{int(allm.refusal)} ({allm.refusal / allm.sum():.0%}) explicit refusals, "
      f"{int(allm.no_match)} no match, {int(allm.ambiguous)} ambiguous.")

# ---------------------------------------------------------------- example replies
ex = (df[df.parse_method.isin(INVALID)]
      .groupby(["model", "parse_method"], group_keys=False)
      .apply(lambda g: g.sample(min(len(g), N_EXAMPLES), random_state=0)))
cols = [c for c in ["model", "parse_method", "persona", "qid", "variant", "reply"] if c in ex]
ex[cols].to_csv(OUT_DIR / "invalid_examples.csv", index=False)
print(f"\nSaved invalid_overview.csv, invalid_breakdown.csv and invalid_examples.csv "
      f"to {OUT_DIR}")
print("Read invalid_examples.csv to check that 'refusal' and 'no_match' replies look right.")