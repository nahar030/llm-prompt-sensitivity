"""Export every prompt the study asked, exactly as it was sent to the models.

Rebuilds the prompts from config.yaml and the question file using the same code as
run_pipeline.py, so the output matches what the models received. No model is called.

Run it from PyCharm (Run button) or `python export_prompts.py`; there are no
command-line arguments. Change the settings below if needed.

Outputs (in OUT_DIR):
  prompts_all.csv     one row per prompt (6 personas x 100 questions x 4 wordings = 2,400),
                      with both the generative and the decision-model version
  prompts_requests.jsonl
                      the exact request body for each prompt and model type
                      (what was POSTed to Ollama, minus per-model settings)
  prompts_example.md  every version of one question, readable, to show in a paper or slides
"""
import json
from pathlib import Path

import pandas as pd
import yaml

from src.clients import option_keys
from src.data import load_questions
from src.prompts import build_prompt_table

# ---------------------------------------------------------------- settings
ROOT = Path(__file__).resolve().parent
CONFIG = ROOT / "config.yaml"
OUT_DIR = ROOT / "outputs" / "prompts"
EXAMPLE_QID = "Q001"          # question shown in prompts_example.md

# ---------------------------------------------------------------- build
cfg = yaml.safe_load(CONFIG.read_text())
data_path = Path(cfg["data"]["path"])
if not data_path.is_absolute():
    data_path = ROOT / data_path
qs, warnings = load_questions(data_path, cfg["data"].get("exclude_options"),
                              cfg["data"].get("min_paraphrases", 1))
for w in warnings:
    print("[data]", w)
prompts = build_prompt_table(qs, cfg["personas"])
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------- prompts_all.csv
rows = []
for i, p in enumerate(prompts, 1):
    rows.append({
        "prompt_id": i,
        "persona": p["persona"],
        "persona_specificity": p["persona_specificity"],
        "qid": p["qid"],
        "variant": p["variant"],                     # orig, p1, p2, p3
        "is_original": p["is_original"],
        "question_text": p["question_text"],
        "options": json.dumps(p["options"], ensure_ascii=False),
        # generative models (/api/chat)
        "generative_system": p["system"],
        "generative_user": p["user"],
        # decision models (/v1/systemone)
        "decision_state": p["state"],
        "decision_instructions": p["question_text"],
        "decision_criteria": json.dumps(dict(zip(option_keys(p["options"]), p["options"])),
                                        ensure_ascii=False),
    })
df = pd.DataFrame(rows)
df.to_csv(OUT_DIR / "prompts_all.csv", index=False)

# ---------------------------------------------------------------- prompts_requests.jsonl
st = cfg["settings"]
with open(OUT_DIR / "prompts_requests.jsonl", "w", encoding="utf-8") as f:
    for i, p in enumerate(prompts, 1):
        ids = dict(prompt_id=i, persona=p["persona"], qid=p["qid"], variant=p["variant"])
        f.write(json.dumps({**ids, "model_type": "generative", "endpoint": "/api/chat",
                            "body": {"messages": [{"role": "system", "content": p["system"]},
                                                  {"role": "user", "content": p["user"]}],
                                     "options": {"temperature": st.get("temperature", 0.0),
                                                 "seed": st.get("seed", 13)}}},
                           ensure_ascii=False) + "\n")
        f.write(json.dumps({**ids, "model_type": "decision", "endpoint": "/v1/systemone",
                            "body": {"state": p["state"],
                                     "questions": {"answer": {
                                         "type": "choice",
                                         "instructions": p["question_text"],
                                         "criteria": dict(zip(option_keys(p["options"]),
                                                              p["options"]))}}}},
                           ensure_ascii=False) + "\n")

# ---------------------------------------------------------------- prompts_example.md
ex = [p for p in prompts if p["qid"] == EXAMPLE_QID]
lines = [f"# All prompts for {EXAMPLE_QID}", "",
         f"{len(ex)} prompts: {df.persona.nunique()} persona conditions x "
         f"{len(ex) // df.persona.nunique()} wordings.", ""]
for p in ex:
    lines += [f"## Persona: {p['persona']} | wording: {p['variant']}", "",
              "**Generative models** (system / user):", "", "```",
              p["system"], "---", p["user"], "```", "",
              "**Decision models** (state / instructions / options):", "", "```",
              p["state"], "---", p["question_text"], "---",
              " | ".join(p["options"]), "```", ""]
(OUT_DIR / "prompts_example.md").write_text("\n".join(lines), encoding="utf-8")

# ---------------------------------------------------------------- summary
print(f"{len(df)} prompts = {df.persona.nunique()} personas x {df.qid.nunique()} questions "
      f"x {df.groupby('qid').variant.nunique().max()} wordings")
print("Each prompt was sent to every model: generative models got the generative_* columns,")
print("decision models the decision_* columns.")
print("Saved to", OUT_DIR)