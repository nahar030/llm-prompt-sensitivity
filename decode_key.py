#!/usr/bin/env python3
"""Show what each saved answer in the cache belongs to.

The keys in responses_cache.jsonl are SHA-256 hashes: they cannot be reversed. This script
goes the other way: it rebuilds every prompt from config.yaml + your data, computes its
key, and looks it up in the cache.

  python decode_keys.py                       # writes outputs/real/cache_decoded.csv
  python decode_keys.py --model kev-9b        # only one model
  python decode_keys.py --key d132f68d        # find one key (a prefix is enough)

Output columns: key, model, persona, qid, variant, question_text, reply, found.
Cache entries that match no current prompt are listed at the end as "unmatched"
(collected with a different config, data or pipeline version).
"""
import argparse
import json
import sys
from pathlib import Path

import pandas as pd
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from src.clients import ResponseCache, make_client  # noqa: E402
from src.data import load_questions  # noqa: E402
from src.prompts import build_prompt_table  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config.yaml")
    ap.add_argument("--data", help="override data.path")
    ap.add_argument("--cache", default="outputs/real/responses_cache.jsonl")
    ap.add_argument("--model", help="only this model (config name)")
    ap.add_argument("--key", help="look up one key or key prefix")
    ap.add_argument("--out", default=None, help="CSV to write (default: next to the cache)")
    a = ap.parse_args()

    cfg = yaml.safe_load(Path(a.config).read_text())
    qs, _ = load_questions(a.data or cfg["data"]["path"], cfg["data"].get("exclude_options"))
    prompts = build_prompt_table(qs, cfg["personas"])
    cache = ResponseCache(Path(a.cache))
    models = cfg.get("models", []) + cfg.get("mock_models", [])
    if a.model:
        models = [m for m in models if m["name"] == a.model]
        if not models:
            sys.exit(f"No model named {a.model} in {a.config}")

    rows, seen = [], set()
    for mcfg in models:
        client = make_client(mcfg, cfg["settings"])
        for p in prompts:
            k = ResponseCache.key(client.cache_parts(p))
            rec = cache.get(k)
            rows.append(dict(key=k, model=client.name, persona=p["persona"], qid=p["qid"],
                             variant=p["variant"], question_text=p["question_text"],
                             reply=rec.get("reply") if rec else None, found=rec is not None))
            if rec:
                seen.add(k)
    df = pd.DataFrame(rows)

    unmatched = [dict(key=k, model=r.get("model"), persona=None, qid=None, variant=None,
                      question_text=None, reply=r.get("reply"), found="unmatched")
                 for k, r in cache.data.items() if k not in seen
                 and (a.model is None or r.get("model") == a.model)]
    df = pd.concat([df, pd.DataFrame(unmatched)], ignore_index=True)

    if a.key:
        hit = df[df.key.str.startswith(a.key)]
        if hit.empty:
            print("No prompt in the current config/data produces that key.")
        else:
            print(hit.drop(columns="key").to_string(index=False, max_colwidth=70))
        return

    out = Path(a.out) if a.out else Path(a.cache).with_name("cache_decoded.csv")
    df.to_csv(out, index=False)
    summ = df.assign(status=df.found.map({True: "found", False: "missing",
                                          "unmatched": "unmatched"}))
    print(summ.groupby(["model", "status"]).size().unstack(fill_value=0).to_string())
    print(f"\nSaved {out}")


if __name__ == "__main__":
    main()