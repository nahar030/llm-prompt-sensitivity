"""Load the human-paraphrase dataset (.numbers / .xlsx / .csv) into a tidy long format.

Expected columns (case-insensitive, extra columns ignored):
  Raw Question            original survey item (OpinionQA / GlobalOpinionQA)
  Modified                (optional) localised version of the original; used as the
                          "original" prompt when present, otherwise Raw Question
  Answers                 answer options, e.g. "['Very good', 'Somewhat good']"
  Source                  dataset name
  Paraphrase Version N    any number of human paraphrases (N = 1, 2, 3, ...)
"""
from __future__ import annotations

import ast
import re
from pathlib import Path

import pandas as pd

PARA_RE = re.compile(r"paraphrase\s*(version)?\s*(\d+)", re.I)


def _read_any(path: Path) -> pd.DataFrame:
    suf = path.suffix.lower()
    if suf == ".numbers":
        from numbers_parser import Document  # pip install numbers-parser

        table = Document(str(path)).sheets[0].tables[0]
        rows = table.rows(values_only=True)
        header = [("" if h is None else str(h)).strip() for h in rows[0]]
        return pd.DataFrame(rows[1:], columns=header)
    if suf in (".xlsx", ".xls"):
        return pd.read_excel(path)
    if suf == ".csv":
        return pd.read_csv(path)
    raise ValueError(f"Unsupported file type: {suf}")


def parse_options(raw) -> list[str]:
    if raw is None or (isinstance(raw, float) and pd.isna(raw)):
        return []
    if isinstance(raw, (list, tuple)):
        return [str(o).strip() for o in raw]
    s = str(raw).strip()
    try:
        val = ast.literal_eval(s)
        if isinstance(val, (list, tuple)):
            return [str(o).strip() for o in val]
    except (ValueError, SyntaxError):
        pass
    sep = ";" if ";" in s else "|" if "|" in s else ","
    return [o.strip().strip("'\"") for o in s.strip("[]").split(sep) if o.strip()]


def _clean(x) -> str:
    if x is None or (isinstance(x, float) and pd.isna(x)):
        return ""
    return re.sub(r"\s+", " ", str(x)).strip()


def load_questions(path: str | Path, exclude_options: list[str] | None = None,
                   min_paraphrases: int = 1) -> tuple[pd.DataFrame, list[str]]:
    """Return (long dataframe with one row per question variant, list of warnings).

    Columns: qid, variant ('orig', 'p1', 'p2', ...), is_original, text, options, source
    """
    path = Path(path)
    df = _read_any(path)
    df.columns = [str(c).strip() for c in df.columns]
    df = df.loc[:, [c for c in df.columns if c and not c.lower().startswith("unnamed")]]
    lower = {c.lower(): c for c in df.columns}

    raw_col = lower.get("raw question")
    mod_col = lower.get("modified")
    ans_col = lower.get("answers") or lower.get("options")
    src_col = lower.get("source")
    if raw_col is None and mod_col is None:
        raise KeyError("Need a 'Raw Question' or 'Modified' column")
    if ans_col is None:
        raise KeyError("Need an 'Answers' column with the option list")

    para_cols = sorted(
        [(int(m.group(2)), c) for c in df.columns if (m := PARA_RE.search(c))]
    )
    exclude = {e.casefold() for e in (exclude_options or [])}
    warnings, records, seen = [], [], set()

    for _, row in df.iterrows():
        orig = _clean(row.get(mod_col)) if mod_col else ""
        orig = orig or _clean(row.get(raw_col))
        if not orig:
            continue
        if orig.casefold() in seen:  # duplicated rows in merged sheets
            warnings.append(f"Duplicate question skipped: {orig[:60]}...")
            continue
        seen.add(orig.casefold())
        opts = [o for o in parse_options(row.get(ans_col)) if o.casefold() not in exclude]
        if len(opts) < 2:
            warnings.append(f"Fewer than 2 options, skipped: {orig[:60]}...")
            continue
        paras = [(n, _clean(row.get(c))) for n, c in para_cols]
        paras = [(n, t) for n, t in paras if t]
        qid = f"Q{len(seen):03d}"
        if len(paras) < min_paraphrases:
            warnings.append(f"{qid}: only {len(paras)} paraphrase(s) (target {min_paraphrases})")
        src = _clean(row.get(src_col)) if src_col else ""
        records.append(dict(qid=qid, variant="orig", is_original=True, text=orig,
                            options=opts, source=src))
        for n, t in paras:
            records.append(dict(qid=qid, variant=f"p{n}", is_original=False, text=t,
                                options=opts, source=src))
    out = pd.DataFrame.from_records(records)
    if out.empty:
        raise ValueError("No usable questions found")
    return out, warnings
