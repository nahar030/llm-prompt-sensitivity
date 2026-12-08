"""Map a free-text model reply onto one of the question's options.

Returns (label, method). label is the option text, or one of the special labels
INVALID / REFUSAL. `method` records how the match was made so parse quality can be
audited (see outputs/parse_audit.csv).
"""
from __future__ import annotations

import difflib
import re

INVALID = "__INVALID__"
REFUSAL = "__REFUSAL__"
REFUSAL_PATTERNS = re.compile(
    r"(as an ai|i (do not|don't|cannot|can't) (have|hold|express|provide|share) "
    r"(personal )?(opinions|views|beliefs)|i'm not able to|i am unable to|i cannot answer)",
    re.I,
)


def _norm(s: str) -> str:
    s = s.casefold().replace("’", "'")
    s = re.sub(r"[*_`\"]", "", s)
    s = re.sub(r"^\s*(answer|final answer|response)\s*[:\-]\s*", "", s)
    return re.sub(r"\s+", " ", s).strip(" .!,;:\n\t")


def parse_answer(reply: str, options: list[str], fuzzy_cutoff: float = 0.85):
    if reply is None or not str(reply).strip():
        return INVALID, "empty"
    # strip <think>...</think> blocks some reasoning models leak into content
    # (also [THINK]...[/THINK] used by Mistral's Magistral)
    raw = re.sub(r"<think>.*?</think>", "", str(reply), flags=re.S | re.I)
    raw = re.sub(r"\[THINK\].*?\[/THINK\]", "", raw, flags=re.S | re.I)
    r = _norm(raw)
    normed = [_norm(o) for o in options]

    # 1) exact
    if r in normed:
        return options[normed.index(r)], "exact"
    # 2) "2", "2.", "(2)", "option 2", "2. Somewhat good"
    m = re.match(r"^\(?(?:option\s*)?(\d+)[\.\):]?(?:\s+(.*))?$", r)
    if m:
        idx = int(m.group(1)) - 1
        if 0 <= idx < len(options):
            rest = m.group(2)
            if not rest or _norm(rest) == normed[idx] or normed[idx].startswith(_norm(rest)):
                return options[idx], "index"
    # 3) option text contained in reply; prefer the longest so "somewhat good" beats "good"
    hits = [i for i, o in enumerate(normed) if re.search(rf"(?<!\w){re.escape(o)}(?!\w)", r)]
    if hits:
        longest = max(hits, key=lambda i: len(normed[i]))
        others = [i for i in hits if i != longest and normed[i] not in normed[longest]]
        if not others:
            return options[longest], "contains"
        return INVALID, "ambiguous"
    # 4) refusal
    if REFUSAL_PATTERNS.search(r):
        return REFUSAL, "refusal"
    # 5) fuzzy
    best = difflib.get_close_matches(r, normed, n=1, cutoff=fuzzy_cutoff)
    if best:
        return options[normed.index(best[0])], "fuzzy"
    return INVALID, "no_match"
