#!/usr/bin/env python3
"""Did each generative model really answer with thinking off?

  python check_thinking.py                  # reads outputs/real/
  python check_thinking.py outputs/real --config my_config.yaml

Run it after a query run (the pilot is enough). For every generative model it reports
four signals and a verdict:

  thinking_rate   share of replies where Ollama returned separate reasoning text
                  (the `thinking` column)
  leaked_rate     share of replies with reasoning inside the answer itself
                  (<think>...</think> or [THINK]...[/THINK] tags)
  long_rate       share of replies longer than 25 words (an option is a few words;
                  a long reply usually means the model explained or reasoned)
  empty_rate      share of empty replies (typical when reasoning used up the whole
                  token budget before an answer was written)
  s_per_call      average seconds per call, from timing.csv (reasoning is slow)

Verdict: "off" when no signal shows reasoning, "ON (ignored think: false)" when the
model reasoned anyway. Models configured to reason (gpt-oss at "low") are labelled
"reasoning by design".
"""
import re
import sys
from pathlib import Path

import pandas as pd
import yaml

TAG = re.compile(r"<think>|\[THINK\]", re.I)


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("out", nargs="?", default="outputs/real")
    ap.add_argument("--config", default="config.yaml")
    args = ap.parse_args()
    out = Path(args.out)
    f = out / "responses_raw.csv"
    if not f.exists():
        sys.exit(f"{f} not found: run a query stage first "
                 "(python run_pipeline.py --stage query, then --stage analyze)")
    df = pd.read_csv(f, keep_default_na=False)
    df = df[df.get("model_type", "generative") == "generative"]
    if df.empty:
        sys.exit("No generative-model replies found.")

    cfg = yaml.safe_load(Path(args.config).read_text())
    think_cfg = {m["name"]: m.get("think", False)
                 for m in cfg.get("models", []) + cfg.get("mock_models", [])}
    timing = {}
    if (out / "timing.csv").exists():
        t = pd.read_csv(out / "timing.csv")
        t = t[t.model != "model"].astype({"new_calls": float, "seconds": float})
        g = t.groupby("model")[["new_calls", "seconds"]].sum()
        timing = (g.seconds / g.new_calls).to_dict()

    rows = []
    for model, g in df.groupby("model", sort=False):
        reply = g.reply.astype(str)
        thinking = g.thinking.astype(str).str.strip()
        r = dict(
            model=model, n=len(g),
            think_setting=str(think_cfg.get(model, "?")),
            thinking_rate=(thinking != "").mean(),
            leaked_rate=reply.str.contains(TAG).mean(),
            long_rate=(reply.str.split().str.len() > 25).mean(),
            empty_rate=(reply.str.strip() == "").mean(),
            s_per_call=timing.get(model, float("nan")),
        )
        reasoned = max(r["thinking_rate"], r["leaked_rate"], r["long_rate"]) > 0.01
        if r["think_setting"] not in ("False", "None"):
            r["verdict"] = "reasoning by design"
        elif reasoned:
            r["verdict"] = "ON (ignored think: false)"
        else:
            r["verdict"] = "off"
        rows.append(r)

    res = pd.DataFrame(rows)
    pd.set_option("display.width", 160)
    print(res.to_string(index=False, float_format=lambda x: f"{x:.2f}"))
    res.to_csv(out / "thinking_check.csv", index=False)
    bad = res[res.verdict.str.startswith("ON")]
    if len(bad):
        print("\nThese models reasoned although think: false was requested:")
        for m in bad.model:
            print(f"  - {m}: see examples with\n"
                  f"    python -c \"import pandas as pd; d=pd.read_csv('{f}', "
                  f"keep_default_na=False); print(d[d.model=='{m}'][['reply','thinking']]"
                  f".head(3).to_string())\"")
        print("Options: keep it and report it as a limitation, or set think: low and "
              "max_tokens: 2048 so all reasoning models are treated alike.")
    print(f"\nSaved {out / 'thinking_check.csv'}")


if __name__ == "__main__":
    main()
