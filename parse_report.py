"""Parse the markdown tables in report.md into pandas DataFrames."""
import re, sys
import pandas as pd

def tables(path):
    lines = open(path, encoding="utf-8").read().splitlines()
    out, heading, i = [], None, 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("#"):
            heading = l.lstrip("#").strip()
        if l.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[:\-| ]+\|$", lines[i+1]):
            hdr = [c.strip() for c in l.strip("|").split("|")]
            rows, j = [], i + 2
            while j < len(lines) and lines[j].startswith("|"):
                rows.append([c.strip() for c in lines[j].strip("|").split("|")])
                j += 1
            df = pd.DataFrame(rows, columns=hdr)
            for c in df.columns:
                conv = pd.to_numeric(df[c].replace("nan", None), errors="coerce")
                if conv.notna().sum() == df[c].ne("nan").sum() and conv.notna().any():
                    df[c] = conv
            out.append((heading, df))
            i = j
            continue
        i += 1
    return out

if __name__ == "__main__":
    for h, d in tables(sys.argv[1]):
        print(h, d.shape, list(d.columns)[:6])
