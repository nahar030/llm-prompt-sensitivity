# Results figures

Makes every figure in the results doc (Figures 1–6, A1, A2) from the
`report.md` that the pipeline's analysis stage writes.

## Run

1. Install the packages: `pip install -r requirements.txt`
   (or let PyCharm install them from `requirements.txt`).
2. Put your `report.md` in this folder, or change `REPORT` near the top of
   `make_figures.py` to its path.
3. Run `make_figures.py` (in PyCharm: right-click → Run). Figures go to the
   `figures` folder here; change `OUT` to save them elsewhere.
Each figure is saved as a 300-dpi PNG and a PDF.

| File | Figure |
|---|---|
| fig1_rq1_consistency_per_model | 1. Consistency per model, no persona (RQ1) |
| fig2_rq2_persona_spread | 2. Each persona's consistency vs. the no-persona CI (RQ2) |
| fig3_rq2_delta_cr_heatmap | 3. ΔCR per model and persona (RQ2) |
| fig4_rq2_answer_shift_vs_delta_cr | 4. (a) Answer shift, (b) ΔCR by model type (RQ2) |
| fig5_rq3_decision_vs_generative | 5. Decision vs. generative models (RQ3) |
| fig6_cross_model_agreement | 6. Cross-model agreement |
| figA1_decision_jsd | A1. Decision-model probability shift (JSD) by persona |
| figA2_invalid_rates | A2. Invalid / refused answers |

## Files

- `make_figures.py`: draws all figures.
- `parse_report.py`: reads the markdown tables in `report.md` into pandas tables.

## Notes

- Rerun the pipeline's analysis stage first (`python run_pipeline.py --stage analyze`)
  if you add models or rerun any, then rerun this script.
- The script finds tables by their section headings in `report.md`
  (e.g. "RQ1 - Consistency per model and persona"). If you rename a heading
  in the pipeline, update the matching line near the top of `make_figures.py`.
- Persona names and order are set in `PERSONAS`, `P_LBL` and `P_STYLE`
  near the top of `make_figures.py`.
