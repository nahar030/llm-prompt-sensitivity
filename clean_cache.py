#!/usr/bin/env python3
"""Remove empty replies from the response cache so they are asked again.

  python clean_cache.py                         # remove empty replies, all models
  python clean_cache.py --model deepseek-r1-32b # only this model
  python clean_cache.py --model deepseek-r1-32b --all   # remove ALL of its replies
  python clean_cache.py --dry-run               # just count, change nothing

A backup of the cache is written next to it before anything is removed.
"""
import argparse
import json
import shutil
import time
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default="outputs/real/responses_cache.jsonl")
    ap.add_argument("--model", help="config name of the model, e.g. deepseek-r1-32b")
    ap.add_argument("--all", action="store_true",
                    help="remove every reply of --model, not only empty ones")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if a.all and not a.model:
        ap.error("--all needs --model")

    path = Path(a.cache)
    lines = [l for l in path.read_text().splitlines() if l.strip()]
    keep, drop = [], {}
    for line in lines:
        rec = json.loads(line)
        m = rec.get("model", "?")
        empty = not str(rec.get("reply", "")).strip() or rec.get("truncated")
        if (a.model is None or m == a.model) and (a.all or empty):
            drop[m] = drop.get(m, 0) + 1
        else:
            keep.append(line)

    if not drop:
        print("Nothing to remove.")
        return
    for m, n in drop.items():
        print(f"{m}: {n} replies {'would be ' if a.dry_run else ''}removed")
    if a.dry_run:
        return
    backup = path.with_suffix(f".backup-{time.strftime('%Y%m%d-%H%M%S')}.jsonl")
    shutil.copy(path, backup)
    path.write_text("\n".join(keep) + ("\n" if keep else ""))
    print(f"Done. {len(keep)} replies kept. Backup: {backup}")


if __name__ == "__main__":
    main()
