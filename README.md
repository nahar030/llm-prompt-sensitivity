# Same Question, Different Words, Different Persona: analysis pipeline

Compares generative (tool/thinking) LLMs with decision models.

This pipeline implements **Method steps 3–4** of the Group 2 proposal. It takes the
human-paraphrase dataset, crosses it with the persona conditions, queries each model at
temperature 0, maps the replies onto the answer options, and computes the stability
metrics: Consistency Rate, Pairwise Agreement and Cohen's κ. These are computed for every
persona and for the no-persona baseline so the two can be compared (RQ1, RQ2).

```
load data ─► build prompts ─► query models (cached) ─► parse answers ─► metrics ─► report
 data.py      prompts.py        clients.py              parsing.py      metrics.py / analysis.py
```

## Quick start

```bash
pip install -r requirements.txt
python tests/test_core.py                 # sanity checks for the metrics and parser
python run_pipeline.py --mock             # offline dry run with synthetic models -> outputs/mock/
```

## Real runs: generative vs. decision models (Ollama)

All models are served through Ollama and run locally; every model fits a single 40 GB GPU (the largest, Nemotron, is 19–25 GB). (The cloud-only DeepSeek-V4.1-Flash, GLM-5.3 and Mistral Large 4 are kept in the config, disabled.) There are two kinds:

* **Generative (tool/thinking) models** answer in text through `/api/chat`. The reply is
  matched to an option.
* **Decision models** answer through `/v1/systemone` in one forward pass with no sampling.
  They return a probability for **every** option. The persona goes in the `state`, the
  question wording in `instructions`, and the options in `criteria`. Requires Ollama 0.35
  or later; 0.40+ is recommended, and `laya` needs 0.40.

| config name | Ollama tag | type | where | notes |
|---|---|---|---|---|
| `gpt-oss-20b` | `gpt-oss:20b` | generative | local, ~14 GB | thinking can't be turned off, runs at `low` |
| `qwen3.8-27b` | `qwen3.8:27b` | generative | local, 18 GB | same base model as the decision model `clef:27b` |
| `glm-4.7-flash` | `glm-4.7-flash:q4_K_M` | generative | local, 19 GB | 30B MoE, ~3B active |
| `gemma4-26b` | `gemma4:26b` | generative | local, 16–19 GB | |
| `magistral-24b` | `magistral:24b` | generative | local, 14 GB | Mistral AI reasoning model |
| `nemotron-3.5-lightning-30b` | `nemotron-3.5-lightning:30b` | generative | local, 19–25 GB | NVIDIA, 30B MoE (3B active) |
| `granite4.2-30b` | `granite4.2:30b` | generative | local, 18 GB | IBM, dense |
| `muse-glimmer-30b` | `muse-glimmer:30b` | generative | local, 18 GB | Meta; thinking can't be fully turned off, runs at `low` |
| `autotrust-jev-9b` | `autotrust-jev:9b` | decision | **Mac only (MLX)** | disabled on the A100 |
| `tev1-4b` | `tev1:4b` | decision | local | also 0.8b |
| `strands-decider-2b` | `strands-decider:2b` | decision | **Mac only (MLX)** | disabled on the A100 |
| `d3-9b` | `d3:9b` | decision | local | also 2b / 4b / 27b |
| `clef-27b` | `clef:27b` | decision | local, 18–20 GB | `clef:cloud` is paid |
| `pplx-decider-flash-4b` | `pplx-decider-flash:4b` | decision | **Mac only (MLX)** | disabled on the A100 |
| `laya-421m` | `laya:421m-english-bf16` | decision | local, <1 GB | 512-token budget per question |
| `nimble-9b` | `nimble:9b` | decision | local | `nimble-v3:9b` is newer |
| `kev-9b` | `kev:9b-q4_K_M` | decision | local, ~5.6 GB | `kev:latest` is an MLX build (Apple Silicon only) |

```bash
# local models
for m in gpt-oss:20b qwen3.8:27b glm-4.7-flash:q4_K_M gemma4:26b magistral:24b \
         nemotron-3.5-lightning:30b granite4.2:30b muse-glimmer:30b \
         tev1:4b d3:9b clef:27b laya:421m-english-bf16 nimble:9b kev:9b-q4_K_M
do ollama pull $m; done


python run_pipeline.py                         # everything
python run_pipeline.py --only tev1-4b d3-9b    # a subset (then --stage analyze)
```

If a model can't run (not pulled, unsupported hardware), it is **skipped with a
message saying how to fix it**, and the other models still run. Re-running resumes from
the cache. Note: `strands-decider` is an MLX (Apple Silicon) build, and the `kev` and `d3`
cards mention Apple Silicon too, so test those three on the GPU machine first.

**Fairness notes for the write-up**
* **Thinking.** Generative models run with thinking off where possible.
  `gpt-oss` and `muse-glimmer` can't turn it off fully, so they run at `low`.
* **Prompt framing.** Chat models get the persona plus answer rules in the system prompt.
  Decision models get the persona plus a one-line framing in `state`. The question
  wording and option order are identical for both (see `src/prompts.py`).
* **Determinism.** Decision models are deterministic (a single forward pass). Chat models
  use temperature 0 plus a fixed seed.
* **Matched pair.** `clef:27b` (decision) is built on Qwen3.8-27B, and `qwen3.8:27b`
  (generative) is in the line-up, so the two compare the same base model in decision vs.
  generative mode. DeepSeek-R1 was dropped because it reasons even with thinking off.

**What's computed for RQ3 (decision vs. generative)**
* Every RQ1/RQ2 metric is computed on each model's top answer, so both types are
  compared on the same footing.
* For decision models only, the pipeline also reports **JSD**: how much the option
  probabilities move between paraphrases. This catches instability that an unchanged top
  answer hides.
* `rq3_model_types.csv` gives mean CR per type × persona, with CIs over models.
  `rq3_model_type_test.csv` gives a Mann–Whitney test on per-model CR.
  `fig_model_types.png` plots both.

**Empty or cut-off replies.** If a model runs out of tokens before answering (usually
because it is reasoning), the reply is not saved, and the next run asks again. To remove
empty replies saved by older versions of the pipeline: `python clean_cache.py --dry-run`,
then `python clean_cache.py` (a backup is made first).

**GPU memory between models.** Models run one at a time, and the pipeline tells Ollama
to unload each one as soon as it finishes, so the next model starts with a free GPU. For
extra safety on a 40 GB card, you can also start the server with
`OLLAMA_MAX_LOADED_MODELS=1 ollama serve`, which never keeps more than one model loaded.

**Checking that thinking is really off.** After a query run (the pilot is enough), run:

```bash
python check_thinking.py            # reads outputs/real/, writes thinking_check.csv
```

It prints one line per generative model with a verdict: `off`, `ON (ignored think:
false)`, or `reasoning by design` (gpt-oss). The verdict is based on four signals: separate
reasoning text returned by Ollama, reasoning tags inside the answer, unusually long replies,
and empty replies (reasoning that used up the token budget). Seconds per call are shown too.

**Reproducibility.** Chat calls use temperature 0 plus a fixed `seed`, so re-runs on the
same machine should match. Report your Ollama version and each model's tag/digest
(`ollama list`).

Responses are cached in `responses_cache.jsonl`. An interrupted run picks up where it
stopped, and changing a model's `think` or `seed` setting triggers fresh calls.

The closed-source API backends (`openai_compat`, `anthropic`) are still in the code and
config, disabled. They are only useful if you get API access later.

## Data format

Use `data/questions.csv`, an `.xlsx` file, or the original `.numbers` file. The
columns are:

| column | meaning |
|---|---|
| `Raw Question` | original survey item |
| `Modified` | localised version of the item (e.g. "your country" → "the U.S."). If this is filled in, it is used as the **original** prompt. |
| `Answers` | option list, e.g. `['Very good', 'Somewhat good', ...]` |
| `Source` | OpinionQA / GlobalOpinionQA |
| `Paraphrase Version 1..N` | the human paraphrases. Any N works; the loader detects them automatically. |

The loader warns about any question with fewer than `min_paraphrases` paraphrases.
To drop `DK/Refused`-style options, list them in `exclude_options`.

## Experimental design

* **Conditions** = persona × question variant × model. Each question has 1 original and P paraphrases.
* **Personas** are set in `config.yaml`. `none` is the baseline (no persona). `self` is
  the "answer as yourself" condition. Each persona is tagged `specificity: loose | specific`
  so RQ2's "loosely defined persona" question can be tested. The persona descriptions in
  the config are placeholders, so swap in the ones you choose from the literature.
* **Prompt**: the persona goes in the system turn, followed by a strict answer-format
  rule. The question and its numbered options go in the user turn. The **option order is
  fixed**, so only the wording and the persona change between conditions.

## Metrics (`src/metrics.py`)

For a question q with answers a₁…a_P to its variants:

| metric | definition | answers |
|---|---|---|
| **CR** (Consistency Rate) | CR_q = (1/P) Σ 1[aᵢ = majority(a)], averaged over questions, with a bootstrap 95% CI over questions. This is the Alhetelah & Ahmad (2026) definition. | RQ1 |
| Strict consistency | share of questions where *every* variant got the same answer | RQ1 |
| **PA** within-model | share of variant pairs that agree | RQ1 |
| **PA** cross-model | PA(M1,M2) = share of identical prompts answered identically (the paper's definition), per persona | RQ1 |
| **Cohen's κ** | rater 1 = answer to the original wording, rater 2 = answer to a paraphrase, pooled over all questions. Reported as standard Cohen (marginal chance) and as Brennan–Prediger ("random labeling" chance, 1/K per item), because the questions have different numbers of options. | RQ1 |
| Fleiss' κ | all variants treated as raters, questions as items | RQ1 |
| Normalised entropy | H(answers)/log K; 0 means stable | RQ1/RQ2 |
| **ΔCR** | CR(persona) − CR(baseline), paired by question; bootstrap CI and Wilcoxon signed-rank test, Holm-corrected across all model×persona tests. Positive values mean the persona **stabilises** answers; negative values mean it **amplifies** sensitivity. | RQ2 |
| Answer-shift rate | how often the same prompt gets a different answer with the persona than without it | RQ2 |
| Loose vs. specific | ΔCR and shift averaged by persona specificity | RQ2b |

**Invalid answers.** With `invalid_policy: category` (the default), refusals and
off-format replies count as their own answer. Refusing one wording and answering another
is real instability. With `drop`, they are excluded instead. Report the invalid rate
either way; it is in the RQ1 table.

**Original included in CR?** `include_original_in_CR: true` uses the original plus the
paraphrases. Set it to `false` for paraphrases only. The base paper doesn't say which it
used, so state your choice in the write-up.

## Outputs (`outputs/<mock|real>/`)

| file | content |
|---|---|
| `report.md` | all tables and figures in one place; start here |
| `rq1_summary.csv` | per model × persona: CR [CI], strict rate, PA, κ (Cohen / BP / Fleiss), invalid rate |
| `rq2_persona_effects.csv` | ΔCR [CI], Wilcoxon p (raw and Holm), answer-shift, stabilises/amplifies label |
| `rq2_specificity.csv` | loose vs. specific personas |
| `cross_model_pa.csv` | model-pair agreement per persona |
| `group_metrics.csv` | per model × persona × question metrics (for your own models/plots) |
| `question_sensitivity.csv` | least stable questions |
| `paraphrase_diagnostics.csv` | paraphrases that flip vs. their original across *all* models. A very high flip rate suggests the paraphrase changed the meaning, so send it back to the writing center. |
| `parse_audit.csv` | replies matched by fuzzy matching or refusal detection, or not matched at all. Spot-check these by hand. |
| `responses_raw.csv` / `responses_parsed.csv` | every prompt, reply and parsed label |
| `rq3_model_types.csv`, `rq3_model_type_test.csv` | decision vs. generative comparison |
| `fig_cr_heatmap.png`, `fig_delta_cr_heatmap.png`, `fig_model_types.png` | RQ1, RQ2, RQ3 figures |

## Notes and caveats

* The `mock` models are synthetic and exist only to test the pipeline. Never report their numbers.
* With the current 3 questions, the CIs are very wide and κ is unstable. The Wilcoxon test
  needs roughly 6 or more non-zero paired differences before it can reach p < .05.
  The pipeline needs no changes as more questions are added.
* **Troubleshooting.** "Cannot reach Ollama" means the Ollama server isn't running.
  "not installed" means the model still needs an `ollama pull`. If a model returns empty
  answers with a `hit num_predict` warning, raise its `max_tokens` or lower its `think`
  setting. A remote GPU server works too: set `OLLAMA_HOST=http://server:11434` or put
  `host:` on the model entry.
