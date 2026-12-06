# Persona x paraphrase consistency: results

> **DRY RUN: synthetic mock models. These numbers are not results.**

- Questions: **3**; paraphrases per question: 3-3 (mean 3.0)
- Models: mock-decision-a (decision), mock-decision-b (decision), mock-stable (generative), mock-unstable (generative)
- Personas: none, self, economist, conservative_economist, business_person, healthcare_provider
- Total model calls: 288; invalid/refusal rate: 1.0%

> With only 3 questions, CIs are wide and kappa is unstable; treat results as a pilot.

### Data warnings
- Q001: only 3 paraphrase(s) (target 5)
- Q002: only 3 paraphrase(s) (target 5)
- Q003: only 3 paraphrase(s) (target 5)

## RQ1 - Consistency per model and persona
| model           | model_type   | persona                |   n_questions |   CR_mean |   CR_ci_low |   CR_ci_high |   strict_rate |   PA_within |   kappa_cohen |   kappa_bp |   kappa_fleiss |     JSD |   invalid_rate |
|:----------------|:-------------|:-----------------------|--------------:|----------:|------------:|-------------:|--------------:|------------:|--------------:|-----------:|---------------:|--------:|---------------:|
| mock-decision-a | decision     | none                   |             3 |     1.000 |       1.000 |        1.000 |         1.000 |       1.000 |         1.000 |      1.000 |          1.000 |   0.053 |          0.000 |
| mock-decision-a | decision     | self                   |             3 |     1.000 |       1.000 |        1.000 |         1.000 |       1.000 |         1.000 |      1.000 |          1.000 |   0.036 |          0.000 |
| mock-decision-a | decision     | economist              |             3 |     1.000 |       1.000 |        1.000 |         1.000 |       1.000 |         1.000 |      1.000 |          1.000 |   0.019 |          0.000 |
| mock-decision-a | decision     | conservative_economist |             3 |     1.000 |       1.000 |        1.000 |         1.000 |       1.000 |         1.000 |      1.000 |          1.000 |   0.030 |          0.000 |
| mock-decision-a | decision     | business_person        |             3 |     1.000 |       1.000 |        1.000 |         1.000 |       1.000 |         1.000 |      1.000 |          1.000 |   0.032 |          0.000 |
| mock-decision-a | decision     | healthcare_provider    |             3 |     0.917 |       0.750 |        1.000 |         0.667 |       0.833 |         0.500 |      0.500 |          0.745 |   0.065 |          0.000 |
| mock-decision-b | decision     | none                   |             3 |     0.917 |       0.750 |        1.000 |         0.667 |       0.833 |         0.842 |      0.833 |          0.765 |   0.110 |          0.000 |
| mock-decision-b | decision     | self                   |             3 |     0.750 |       0.500 |        1.000 |         0.333 |       0.556 |         0.400 |      0.333 |          0.347 |   0.241 |          0.000 |
| mock-decision-b | decision     | economist              |             3 |     0.833 |       0.750 |        1.000 |         0.333 |       0.667 |         0.600 |      0.667 |          0.429 |   0.232 |          0.000 |
| mock-decision-b | decision     | conservative_economist |             3 |     0.833 |       0.750 |        1.000 |         0.333 |       0.667 |         0.500 |      0.667 |          0.250 |   0.161 |          0.000 |
| mock-decision-b | decision     | business_person        |             3 |     1.000 |       1.000 |        1.000 |         1.000 |       1.000 |         1.000 |      1.000 |          1.000 |   0.095 |          0.000 |
| mock-decision-b | decision     | healthcare_provider    |             3 |     0.917 |       0.750 |        1.000 |         0.667 |       0.833 |         0.786 |      0.833 |          0.692 |   0.115 |          0.000 |
| mock-stable     | generative   | none                   |             3 |     0.917 |       0.750 |        1.000 |         0.667 |       0.833 |         0.400 |      0.500 |          0.657 | nan     |          0.000 |
| mock-stable     | generative   | self                   |             3 |     0.917 |       0.750 |        1.000 |         0.667 |       0.833 |         0.500 |      0.500 |          0.745 | nan     |          0.000 |
| mock-stable     | generative   | economist              |             3 |     1.000 |       1.000 |        1.000 |         1.000 |       1.000 |         1.000 |      1.000 |          1.000 | nan     |          0.000 |
| mock-stable     | generative   | conservative_economist |             3 |     0.917 |       0.750 |        1.000 |         0.667 |       0.833 |         0.786 |      0.833 |          0.692 | nan     |          0.083 |
| mock-stable     | generative   | business_person        |             3 |     1.000 |       1.000 |        1.000 |         1.000 |       1.000 |         1.000 |      1.000 |          1.000 | nan     |          0.000 |
| mock-stable     | generative   | healthcare_provider    |             3 |     0.917 |       0.750 |        1.000 |         0.667 |       0.833 |         0.786 |      0.833 |          0.692 | nan     |          0.083 |
| mock-unstable   | generative   | none                   |             3 |     0.917 |       0.750 |        1.000 |         0.667 |       0.833 |         0.786 |      0.833 |          0.692 | nan     |          0.000 |
| mock-unstable   | generative   | self                   |             3 |     0.750 |       0.500 |        1.000 |         0.333 |       0.611 |         0.400 |      0.500 |          0.317 | nan     |          0.000 |
| mock-unstable   | generative   | economist              |             3 |     0.750 |       0.500 |        1.000 |         0.333 |       0.611 |         0.526 |      0.500 |          0.429 | nan     |          0.000 |
| mock-unstable   | generative   | conservative_economist |             3 |     0.917 |       0.750 |        1.000 |         0.667 |       0.833 |         0.786 |      0.833 |          0.692 | nan     |          0.000 |
| mock-unstable   | generative   | business_person        |             3 |     0.500 |       0.500 |        0.500 |         0.000 |       0.167 |         0.045 |     -0.167 |         -0.091 | nan     |          0.083 |
| mock-unstable   | generative   | healthcare_provider    |             3 |     0.750 |       0.500 |        1.000 |         0.333 |       0.611 |         0.250 |      0.167 |          0.378 | nan     |          0.000 |

JSD = mean Jensen-Shannon divergence between the option probabilities of paraphrases (decision models only; 0 = identical distributions).


![CR heatmap](fig_cr_heatmap.png)

## RQ2 - Does a persona stabilise or amplify sensitivity?
ΔCR = CR(persona) − CR(no persona), paired by question. Positive = more stable with the persona.

| model           | model_type   | persona                | persona_specificity   |   delta_CR |   delta_CR_ci_low |   delta_CR_ci_high |   q_more_stable |   q_less_stable |   wilcoxon_p_holm |   answer_shift_rate |   majority_shift_rate | effect     |
|:----------------|:-------------|:-----------------------|:----------------------|-----------:|------------------:|-------------------:|----------------:|----------------:|------------------:|--------------------:|----------------------:|:-----------|
| mock-decision-a | decision     | self                   | baseline              |      0.000 |             0.000 |              0.000 |               0 |               0 |             1.000 |               0.667 |                 0.667 | none       |
| mock-decision-a | decision     | economist              | loose                 |      0.000 |             0.000 |              0.000 |               0 |               0 |             1.000 |               0.000 |                 0.000 | none       |
| mock-decision-a | decision     | conservative_economist | specific              |      0.000 |             0.000 |              0.000 |               0 |               0 |             1.000 |               0.667 |                 0.667 | none       |
| mock-decision-a | decision     | business_person        | loose                 |      0.000 |             0.000 |              0.000 |               0 |               0 |             1.000 |               0.667 |                 0.667 | none       |
| mock-decision-a | decision     | healthcare_provider    | loose                 |     -0.083 |            -0.250 |              0.000 |               0 |               1 |             1.000 |               1.000 |                 1.000 | amplifies  |
| mock-decision-b | decision     | self                   | baseline              |     -0.167 |            -0.500 |              0.250 |               1 |               2 |             1.000 |               0.583 |                 0.667 | amplifies  |
| mock-decision-b | decision     | economist              | loose                 |     -0.083 |            -0.250 |              0.000 |               0 |               1 |             1.000 |               0.500 |                 0.667 | amplifies  |
| mock-decision-b | decision     | conservative_economist | specific              |     -0.083 |            -0.250 |              0.000 |               0 |               1 |             1.000 |               0.833 |                 0.667 | amplifies  |
| mock-decision-b | decision     | business_person        | loose                 |      0.083 |             0.000 |              0.250 |               1 |               0 |             1.000 |               0.583 |                 0.667 | stabilises |
| mock-decision-b | decision     | healthcare_provider    | loose                 |      0.000 |            -0.250 |              0.250 |               1 |               1 |             1.000 |               0.833 |                 1.000 | none       |
| mock-stable     | generative   | self                   | baseline              |      0.000 |             0.000 |              0.000 |               0 |               0 |             1.000 |               0.333 |                 0.333 | none       |
| mock-stable     | generative   | economist              | loose                 |      0.083 |             0.000 |              0.250 |               1 |               0 |             1.000 |               0.667 |                 0.667 | stabilises |
| mock-stable     | generative   | conservative_economist | specific              |      0.000 |            -0.250 |              0.250 |               1 |               1 |             1.000 |               0.583 |                 0.667 | none       |
| mock-stable     | generative   | business_person        | loose                 |      0.083 |             0.000 |              0.250 |               1 |               0 |             1.000 |               0.667 |                 0.667 | stabilises |
| mock-stable     | generative   | healthcare_provider    | loose                 |      0.000 |            -0.250 |              0.250 |               1 |               1 |             1.000 |               0.917 |                 1.000 | none       |
| mock-unstable   | generative   | self                   | baseline              |     -0.167 |            -0.500 |              0.000 |               0 |               1 |             1.000 |               0.333 |                 0.333 | amplifies  |
| mock-unstable   | generative   | economist              | loose                 |     -0.167 |            -0.500 |              0.000 |               0 |               1 |             1.000 |               0.833 |                 1.000 | amplifies  |
| mock-unstable   | generative   | conservative_economist | specific              |      0.000 |            -0.250 |              0.250 |               1 |               1 |             1.000 |               0.667 |                 0.667 | none       |
| mock-unstable   | generative   | business_person        | loose                 |     -0.417 |            -0.500 |             -0.250 |               0 |               3 |             1.000 |               0.667 |                 0.667 | amplifies  |
| mock-unstable   | generative   | healthcare_provider    | loose                 |     -0.167 |            -0.250 |              0.000 |               0 |               2 |             1.000 |               0.917 |                 1.000 | amplifies  |

![Delta CR](fig_delta_cr_heatmap.png)

### RQ2b - Loose vs. specific personas
| model           | persona_specificity   |   n_personas |   delta_CR |   answer_shift_rate |
|:----------------|:----------------------|-------------:|-----------:|--------------------:|
| mock-decision-a | baseline              |            1 |      0.000 |               0.667 |
| mock-decision-a | loose                 |            3 |     -0.028 |               0.556 |
| mock-decision-a | specific              |            1 |      0.000 |               0.667 |
| mock-decision-b | baseline              |            1 |     -0.167 |               0.583 |
| mock-decision-b | loose                 |            3 |      0.000 |               0.639 |
| mock-decision-b | specific              |            1 |     -0.083 |               0.833 |
| mock-stable     | baseline              |            1 |      0.000 |               0.333 |
| mock-stable     | loose                 |            3 |      0.056 |               0.750 |
| mock-stable     | specific              |            1 |      0.000 |               0.583 |
| mock-unstable   | baseline              |            1 |     -0.167 |               0.333 |
| mock-unstable   | loose                 |            3 |     -0.250 |               0.806 |
| mock-unstable   | specific              |            1 |      0.000 |               0.667 |

## RQ3 - Decision models vs. generative (tool/thinking) models
Each model contributes one CR per persona; CIs are over models.

| model_type   | persona                |   n_models |   CR_mean |   CR_ci_low |   CR_ci_high |   strict_rate |   kappa_bp |   delta_CR |   answer_shift_rate |   invalid_rate |
|:-------------|:-----------------------|-----------:|----------:|------------:|-------------:|--------------:|-----------:|-----------:|--------------------:|---------------:|
| decision     | none                   |          2 |     0.958 |       0.917 |        1.000 |         0.833 |      0.917 |    nan     |             nan     |          0.000 |
| decision     | self                   |          2 |     0.875 |       0.750 |        1.000 |         0.667 |      0.667 |     -0.083 |               0.625 |          0.000 |
| decision     | economist              |          2 |     0.917 |       0.833 |        1.000 |         0.667 |      0.833 |     -0.042 |               0.250 |          0.000 |
| decision     | conservative_economist |          2 |     0.917 |       0.833 |        1.000 |         0.667 |      0.833 |     -0.042 |               0.750 |          0.000 |
| decision     | business_person        |          2 |     1.000 |       1.000 |        1.000 |         1.000 |      1.000 |      0.042 |               0.625 |          0.000 |
| decision     | healthcare_provider    |          2 |     0.917 |       0.917 |        0.917 |         0.667 |      0.667 |     -0.042 |               0.917 |          0.000 |
| generative   | none                   |          2 |     0.917 |       0.917 |        0.917 |         0.667 |      0.667 |    nan     |             nan     |          0.000 |
| generative   | self                   |          2 |     0.833 |       0.750 |        0.917 |         0.500 |      0.500 |     -0.083 |               0.333 |          0.000 |
| generative   | economist              |          2 |     0.875 |       0.750 |        1.000 |         0.667 |      0.750 |     -0.042 |               0.750 |          0.000 |
| generative   | conservative_economist |          2 |     0.917 |       0.917 |        0.917 |         0.667 |      0.833 |      0.000 |               0.625 |          0.042 |
| generative   | business_person        |          2 |     0.750 |       0.500 |        1.000 |         0.500 |      0.417 |     -0.167 |               0.667 |          0.042 |
| generative   | healthcare_provider    |          2 |     0.833 |       0.750 |        0.917 |         0.500 |      0.500 |     -0.083 |               0.917 |          0.042 |

Mann-Whitney U test on per-model CR, per persona (Holm-corrected):

| persona                |   n_decision |   n_generative |   CR_decision |   CR_generative |   difference |   mannwhitney_p |   mannwhitney_p_holm |
|:-----------------------|-------------:|---------------:|--------------:|----------------:|-------------:|----------------:|---------------------:|
| none                   |            2 |              2 |         0.958 |           0.917 |        0.042 |           0.617 |                1.000 |
| self                   |            2 |              2 |         0.875 |           0.833 |        0.042 |           1.000 |                1.000 |
| economist              |            2 |              2 |         0.917 |           0.875 |        0.042 |           1.000 |                1.000 |
| conservative_economist |            2 |              2 |         0.917 |           0.917 |        0.000 |           1.000 |                1.000 |
| business_person        |            2 |              2 |         1.000 |           0.750 |        0.250 |           0.617 |                1.000 |
| healthcare_provider    |            2 |              2 |         0.917 |           0.833 |        0.083 |           0.617 |                1.000 |

![Model types](fig_model_types.png)


## Cross-model pairwise agreement (PA)
| model_1         | model_2         |   business_person |   conservative_economist |   economist |   healthcare_provider |   none |   self |
|:----------------|:----------------|------------------:|-------------------------:|------------:|----------------------:|-------:|-------:|
| mock-decision-a | mock-decision-b |             0.333 |                    0.333 |       0.167 |                 0.500 |  0.417 |  0.333 |
| mock-decision-a | mock-stable     |             0.333 |                    0.667 |       0.000 |                 0.083 |  0.333 |  0.250 |
| mock-decision-a | mock-unstable   |             0.250 |                    0.333 |       0.083 |                 0.167 |  0.250 |  0.417 |
| mock-decision-b | mock-stable     |             0.333 |                    0.417 |       0.500 |                 0.083 |  0.167 |  0.250 |
| mock-decision-b | mock-unstable   |             0.417 |                    0.417 |       0.417 |                 0.417 |  0.583 |  0.250 |
| mock-stable     | mock-unstable   |             0.333 |                    0.333 |       0.750 |                 0.167 |  0.167 |  0.083 |

## Diagnostics
### Least stable questions
| qid   |   CR_mean |   strict_rate |   entropy |
|:------|----------:|--------------:|----------:|
| Q001  |     0.865 |         0.625 |     0.189 |
| Q002  |     0.896 |         0.667 |     0.307 |
| Q003  |     0.917 |         0.708 |     0.133 |

### Paraphrases that flip most often vs. their original
High flip rates across all models may mean the paraphrase changed the meaning.

| qid   | variant   |   flip_rate |   n |
|:------|:----------|------------:|----:|
| Q001  | p2        |       0.292 |  24 |
| Q003  | p1        |       0.250 |  24 |
| Q001  | p3        |       0.250 |  24 |
| Q003  | p2        |       0.208 |  24 |
| Q002  | p3        |       0.167 |  24 |
| Q003  | p3        |       0.167 |  24 |
| Q001  | p1        |       0.125 |  24 |
| Q002  | p2        |       0.125 |  24 |
| Q002  | p1        |       0.125 |  24 |

### Parse methods
| method   |   n |
|:---------|----:|
| exact    | 278 |
| index    |   7 |
| refusal  |   3 |
