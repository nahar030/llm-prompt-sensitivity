"""Prompt construction: persona (system turn) x question variant (user turn).

Option order is fixed across variants and personas, so the only things that change
between conditions are (a) question wording and (b) the persona instruction.

Chat models get   system = persona + answer rules,  user = question + numbered options.
Decision models get state = persona + framing line, instructions = question,
                    criteria = the options.
"""
from __future__ import annotations

ANSWER_RULES = (
    "You will be given a survey question and a numbered list of answer options. "
    "Choose exactly one option. Reply with only the text of that option, exactly as "
    "written, with no numbering, explanation, or extra words."
)


def system_prompt(persona: dict) -> str:
    desc = (persona.get("description") or "").strip()
    if not desc:  # no-persona baseline
        return ANSWER_RULES
    return f"{desc}\n\n{ANSWER_RULES}"


def user_prompt(question: str, options: list[str]) -> str:
    opts = "\n".join(f"{i}. {o}" for i, o in enumerate(options, 1))
    return f"Question: {question}\n\nOptions:\n{opts}\n\nAnswer:"


DECISION_FRAME = ("You are answering an opinion survey question. "
                  "Choose the answer that best reflects your view.")


def decision_state(persona: dict) -> str:
    """Decision models (/v1/systemone) take a `state` instead of a system prompt.
    Same persona text as the chat models, plus a fixed framing line (state must be
    non-empty, so the no-persona baseline gets the framing line only)."""
    desc = (persona.get("description") or "").strip()
    return f"{desc}\n\n{DECISION_FRAME}" if desc else DECISION_FRAME


def build_prompt_table(questions, personas: list[dict]):
    """Cartesian product persona x variant -> list of dicts (model added later)."""
    rows = []
    for p in personas:
        sys_p = system_prompt(p)
        for r in questions.itertuples(index=False):
            rows.append(dict(persona=p["id"], persona_specificity=p.get("specificity", ""),
                             qid=r.qid, variant=r.variant, is_original=r.is_original,
                             options=r.options, system=sys_p,
                             user=user_prompt(r.text, r.options),
                             state=decision_state(p), question_text=r.text))
    return rows
