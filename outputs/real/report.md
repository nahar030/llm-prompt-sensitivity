# Persona x paraphrase consistency: results

- Questions: **100**; paraphrases per question: 3-3 (mean 3.0)
- Models: gpt-oss-20b (generative), qwen3.8-27b (generative), glm-4.7-flash (generative), gemma4-26b (generative), magistral-24b (generative), nemotron-3.5-lightning-30b (generative), granite4.2-30b (generative), muse-glimmer-30b (generative), autotrust-jev-9b (decision), tev1-4b (decision), strands-decider-2b (decision), d3-9b (decision), clef-27b (decision), pplx-decider-flash-4b (decision), laya-421m (decision), nimble-9b (decision), kev-9b (decision)
- Personas: none, self, economist, conservative_economist, business_person, healthcare_provider
- Total model calls: 40794; invalid/refusal rate: 1.2%

## RQ1 - Consistency per model and persona
| model                      | model_type   | persona                |   n_questions |   CR_mean |   CR_ci_low |   CR_ci_high |   strict_rate |   PA_within |   kappa_cohen |   kappa_bp |   kappa_fleiss |     JSD |   invalid_rate |
|:---------------------------|:-------------|:-----------------------|--------------:|----------:|------------:|-------------:|--------------:|------------:|--------------:|-----------:|---------------:|--------:|---------------:|
| gpt-oss-20b                | generative   | none                   |           100 |     0.830 |       0.792 |        0.868 |         0.500 |       0.713 |         0.572 |      0.558 |          0.586 | nan     |          0.003 |
| gpt-oss-20b                | generative   | self                   |           100 |     0.855 |       0.820 |        0.892 |         0.570 |       0.757 |         0.633 |      0.628 |          0.642 | nan     |          0.003 |
| gpt-oss-20b                | generative   | economist              |           100 |     0.855 |       0.820 |        0.887 |         0.540 |       0.743 |         0.661 |      0.653 |          0.627 | nan     |          0.005 |
| gpt-oss-20b                | generative   | conservative_economist |           100 |     0.840 |       0.802 |        0.875 |         0.520 |       0.728 |         0.641 |      0.623 |          0.615 | nan     |          0.000 |
| gpt-oss-20b                | generative   | business_person        |           100 |     0.873 |       0.838 |        0.905 |         0.590 |       0.773 |         0.683 |      0.682 |          0.664 | nan     |          0.000 |
| gpt-oss-20b                | generative   | healthcare_provider    |           100 |     0.830 |       0.790 |        0.870 |         0.530 |       0.717 |         0.639 |      0.628 |          0.594 | nan     |          0.003 |
| qwen3.8-27b                | generative   | none                   |           100 |     0.865 |       0.830 |        0.900 |         0.580 |       0.758 |         0.644 |      0.633 |          0.655 | nan     |          0.003 |
| qwen3.8-27b                | generative   | self                   |           100 |     0.855 |       0.815 |        0.890 |         0.570 |       0.757 |         0.638 |      0.623 |          0.656 | nan     |          0.003 |
| qwen3.8-27b                | generative   | economist              |           100 |     0.850 |       0.812 |        0.887 |         0.580 |       0.748 |         0.624 |      0.622 |          0.630 | nan     |          0.003 |
| qwen3.8-27b                | generative   | conservative_economist |           100 |     0.900 |       0.868 |        0.930 |         0.700 |       0.825 |         0.764 |      0.762 |          0.745 | nan     |          0.003 |
| qwen3.8-27b                | generative   | business_person        |           100 |     0.863 |       0.828 |        0.897 |         0.580 |       0.762 |         0.646 |      0.648 |          0.644 | nan     |          0.003 |
| qwen3.8-27b                | generative   | healthcare_provider    |           100 |     0.845 |       0.805 |        0.882 |         0.550 |       0.733 |         0.598 |      0.578 |          0.625 | nan     |          0.003 |
| glm-4.7-flash              | generative   | none                   |           100 |     0.868 |       0.830 |        0.902 |         0.620 |       0.773 |         0.654 |      0.667 |          0.654 | nan     |          0.003 |
| glm-4.7-flash              | generative   | self                   |           100 |     0.860 |       0.820 |        0.895 |         0.590 |       0.758 |         0.616 |      0.618 |          0.642 | nan     |          0.003 |
| glm-4.7-flash              | generative   | economist              |           100 |     0.858 |       0.818 |        0.897 |         0.610 |       0.758 |         0.660 |      0.658 |          0.646 | nan     |          0.005 |
| glm-4.7-flash              | generative   | conservative_economist |           100 |     0.868 |       0.828 |        0.902 |         0.620 |       0.773 |         0.661 |      0.667 |          0.662 | nan     |          0.010 |
| glm-4.7-flash              | generative   | business_person        |           100 |     0.873 |       0.835 |        0.907 |         0.640 |       0.782 |         0.657 |      0.672 |          0.660 | nan     |          0.003 |
| glm-4.7-flash              | generative   | healthcare_provider    |           100 |     0.860 |       0.823 |        0.897 |         0.590 |       0.762 |         0.629 |      0.643 |          0.637 | nan     |          0.003 |
| gemma4-26b                 | generative   | none                   |           100 |     0.829 |       0.790 |        0.868 |         0.530 |       0.715 |         0.633 |      0.572 |          0.635 | nan     |          0.168 |
| gemma4-26b                 | generative   | self                   |           100 |     0.790 |       0.755 |        0.828 |         0.380 |       0.633 |         0.510 |      0.414 |          0.543 | nan     |          0.287 |
| gemma4-26b                 | generative   | economist              |           100 |     0.843 |       0.805 |        0.880 |         0.560 |       0.735 |         0.643 |      0.588 |          0.660 | nan     |          0.102 |
| gemma4-26b                 | generative   | conservative_economist |           100 |     0.845 |       0.810 |        0.880 |         0.530 |       0.728 |         0.635 |      0.598 |          0.632 | nan     |          0.028 |
| gemma4-26b                 | generative   | business_person        |           100 |     0.868 |       0.833 |        0.902 |         0.590 |       0.768 |         0.709 |      0.692 |          0.674 | nan     |          0.037 |
| gemma4-26b                 | generative   | healthcare_provider    |           100 |     0.775 |       0.735 |        0.815 |         0.360 |       0.620 |         0.563 |      0.469 |          0.536 | nan     |          0.360 |
| magistral-24b              | generative   | none                   |           100 |     0.868 |       0.835 |        0.897 |         0.560 |       0.760 |         0.703 |      0.692 |          0.657 | nan     |          0.013 |
| magistral-24b              | generative   | self                   |           100 |     0.880 |       0.843 |        0.917 |         0.680 |       0.805 |         0.763 |      0.752 |          0.724 | nan     |          0.007 |
| magistral-24b              | generative   | economist              |           100 |     0.867 |       0.829 |        0.903 |         0.630 |       0.777 |         0.707 |      0.696 |          0.680 | nan     |          0.008 |
| magistral-24b              | generative   | conservative_economist |           100 |     0.877 |       0.843 |        0.912 |         0.640 |       0.797 |         0.722 |      0.712 |          0.707 | nan     |          0.013 |
| magistral-24b              | generative   | business_person        |           100 |     0.892 |       0.860 |        0.920 |         0.650 |       0.807 |         0.762 |      0.757 |          0.720 | nan     |          0.005 |
| magistral-24b              | generative   | healthcare_provider    |           100 |     0.865 |       0.828 |        0.900 |         0.610 |       0.773 |         0.707 |      0.689 |          0.683 | nan     |          0.005 |
| nemotron-3.5-lightning-30b | generative   | none                   |           100 |     0.848 |       0.807 |        0.885 |         0.570 |       0.743 |         0.600 |      0.593 |          0.631 | nan     |          0.003 |
| nemotron-3.5-lightning-30b | generative   | self                   |           100 |     0.853 |       0.815 |        0.887 |         0.580 |       0.752 |         0.644 |      0.623 |          0.655 | nan     |          0.005 |
| nemotron-3.5-lightning-30b | generative   | economist              |           100 |     0.850 |       0.812 |        0.887 |         0.570 |       0.745 |         0.626 |      0.608 |          0.642 | nan     |          0.003 |
| nemotron-3.5-lightning-30b | generative   | conservative_economist |           100 |     0.858 |       0.820 |        0.892 |         0.570 |       0.753 |         0.673 |      0.638 |          0.669 | nan     |          0.005 |
| nemotron-3.5-lightning-30b | generative   | business_person        |           100 |     0.830 |       0.790 |        0.870 |         0.540 |       0.718 |         0.599 |      0.573 |          0.608 | nan     |          0.003 |
| nemotron-3.5-lightning-30b | generative   | healthcare_provider    |           100 |     0.835 |       0.797 |        0.873 |         0.540 |       0.723 |         0.578 |      0.548 |          0.619 | nan     |          0.003 |
| granite4.2-30b             | generative   | none                   |           100 |     0.849 |       0.812 |        0.885 |         0.550 |       0.730 |         0.643 |      0.626 |          0.622 | nan     |          0.025 |
| granite4.2-30b             | generative   | self                   |           100 |     0.855 |       0.815 |        0.892 |         0.620 |       0.758 |         0.678 |      0.653 |          0.670 | nan     |          0.028 |
| granite4.2-30b             | generative   | economist              |           100 |     0.863 |       0.825 |        0.897 |         0.610 |       0.767 |         0.687 |      0.662 |          0.681 | nan     |          0.018 |
| granite4.2-30b             | generative   | conservative_economist |           100 |     0.885 |       0.848 |        0.920 |         0.690 |       0.812 |         0.733 |      0.702 |          0.750 | nan     |          0.007 |
| granite4.2-30b             | generative   | business_person        |           100 |     0.855 |       0.818 |        0.892 |         0.600 |       0.757 |         0.688 |      0.662 |          0.667 | nan     |          0.013 |
| granite4.2-30b             | generative   | healthcare_provider    |           100 |     0.843 |       0.802 |        0.880 |         0.560 |       0.730 |         0.630 |      0.593 |          0.638 | nan     |          0.028 |
| muse-glimmer-30b           | generative   | none                   |           100 |     0.885 |       0.853 |        0.915 |         0.610 |       0.790 |         0.700 |      0.667 |          0.719 | nan     |          0.003 |
| muse-glimmer-30b           | generative   | self                   |           100 |     0.877 |       0.840 |        0.910 |         0.640 |       0.793 |         0.727 |      0.697 |          0.723 | nan     |          0.005 |
| muse-glimmer-30b           | generative   | economist              |           100 |     0.863 |       0.828 |        0.900 |         0.590 |       0.767 |         0.655 |      0.623 |          0.683 | nan     |          0.000 |
| muse-glimmer-30b           | generative   | conservative_economist |           100 |     0.858 |       0.823 |        0.893 |         0.580 |       0.763 |         0.676 |      0.658 |          0.668 | nan     |          0.000 |
| muse-glimmer-30b           | generative   | business_person        |           100 |     0.873 |       0.838 |        0.905 |         0.600 |       0.780 |         0.685 |      0.658 |          0.700 | nan     |          0.000 |
| muse-glimmer-30b           | generative   | healthcare_provider    |           100 |     0.870 |       0.833 |        0.905 |         0.620 |       0.780 |         0.699 |      0.667 |          0.705 | nan     |          0.003 |
| autotrust-jev-9b           | decision     | none                   |           100 |     0.882 |       0.848 |        0.913 |         0.630 |       0.793 |         0.734 |      0.727 |          0.701 |   0.030 |          0.000 |
| autotrust-jev-9b           | decision     | self                   |           100 |     0.890 |       0.855 |        0.922 |         0.650 |       0.803 |         0.737 |      0.727 |          0.718 |   0.030 |          0.000 |
| autotrust-jev-9b           | decision     | economist              |           100 |     0.897 |       0.865 |        0.925 |         0.660 |       0.817 |         0.775 |      0.772 |          0.731 |   0.031 |          0.000 |
| autotrust-jev-9b           | decision     | conservative_economist |           100 |     0.850 |       0.812 |        0.887 |         0.590 |       0.752 |         0.663 |      0.648 |          0.644 |   0.032 |          0.000 |
| autotrust-jev-9b           | decision     | business_person        |           100 |     0.897 |       0.865 |        0.927 |         0.670 |       0.822 |         0.777 |      0.777 |          0.736 |   0.027 |          0.000 |
| autotrust-jev-9b           | decision     | healthcare_provider    |           100 |     0.900 |       0.868 |        0.932 |         0.690 |       0.828 |         0.778 |      0.772 |          0.753 |   0.031 |          0.000 |
| tev1-4b                    | decision     | none                   |           100 |     0.877 |       0.838 |        0.915 |         0.670 |       0.805 |         0.715 |      0.707 |          0.718 |   0.032 |          0.000 |
| tev1-4b                    | decision     | self                   |           100 |     0.870 |       0.833 |        0.907 |         0.640 |       0.788 |         0.697 |      0.687 |          0.694 |   0.036 |          0.000 |
| tev1-4b                    | decision     | economist              |           100 |     0.870 |       0.835 |        0.902 |         0.580 |       0.770 |         0.645 |      0.638 |          0.666 |   0.036 |          0.000 |
| tev1-4b                    | decision     | conservative_economist |           100 |     0.805 |       0.762 |        0.845 |         0.470 |       0.678 |         0.540 |      0.533 |          0.528 |   0.039 |          0.000 |
| tev1-4b                    | decision     | business_person        |           100 |     0.835 |       0.792 |        0.875 |         0.540 |       0.732 |         0.607 |      0.603 |          0.606 |   0.033 |          0.000 |
| tev1-4b                    | decision     | healthcare_provider    |           100 |     0.843 |       0.805 |        0.877 |         0.530 |       0.735 |         0.564 |      0.558 |          0.612 |   0.035 |          0.000 |
| strands-decider-2b         | decision     | none                   |           100 |     0.850 |       0.815 |        0.885 |         0.530 |       0.735 |         0.620 |      0.598 |          0.628 |   0.019 |          0.000 |
| strands-decider-2b         | decision     | self                   |           100 |     0.855 |       0.818 |        0.890 |         0.560 |       0.750 |         0.644 |      0.623 |          0.650 |   0.018 |          0.000 |
| strands-decider-2b         | decision     | economist              |           100 |     0.855 |       0.820 |        0.887 |         0.540 |       0.745 |         0.630 |      0.608 |          0.642 |   0.020 |          0.000 |
| strands-decider-2b         | decision     | conservative_economist |           100 |     0.902 |       0.870 |        0.935 |         0.700 |       0.835 |         0.750 |      0.747 |          0.759 |   0.022 |          0.000 |
| strands-decider-2b         | decision     | business_person        |           100 |     0.835 |       0.797 |        0.870 |         0.490 |       0.715 |         0.582 |      0.548 |          0.606 |   0.018 |          0.000 |
| strands-decider-2b         | decision     | healthcare_provider    |           100 |     0.860 |       0.825 |        0.895 |         0.570 |       0.752 |         0.649 |      0.628 |          0.653 |   0.019 |          0.000 |
| d3-9b                      | decision     | none                   |           100 |     0.887 |       0.858 |        0.920 |         0.630 |       0.798 |         0.732 |      0.717 |          0.716 |   0.017 |          0.000 |
| d3-9b                      | decision     | self                   |           100 |     0.885 |       0.853 |        0.920 |         0.660 |       0.807 |         0.736 |      0.722 |          0.728 |   0.017 |          0.000 |
| d3-9b                      | decision     | economist              |           100 |     0.885 |       0.853 |        0.917 |         0.630 |       0.797 |         0.723 |      0.707 |          0.714 |   0.017 |          0.000 |
| d3-9b                      | decision     | conservative_economist |           100 |     0.882 |       0.850 |        0.912 |         0.620 |       0.793 |         0.739 |      0.727 |          0.706 |   0.023 |          0.000 |
| d3-9b                      | decision     | business_person        |           100 |     0.868 |       0.835 |        0.900 |         0.580 |       0.770 |         0.693 |      0.682 |          0.670 |   0.015 |          0.000 |
| d3-9b                      | decision     | healthcare_provider    |           100 |     0.887 |       0.852 |        0.922 |         0.660 |       0.805 |         0.764 |      0.747 |          0.729 |   0.016 |          0.000 |
| clef-27b                   | decision     | none                   |           100 |     0.850 |       0.818 |        0.885 |         0.550 |       0.748 |         0.639 |      0.628 |          0.638 |   0.033 |          0.000 |
| clef-27b                   | decision     | self                   |           100 |     0.860 |       0.823 |        0.895 |         0.580 |       0.767 |         0.652 |      0.633 |          0.670 |   0.032 |          0.000 |
| clef-27b                   | decision     | economist              |           100 |     0.843 |       0.805 |        0.877 |         0.550 |       0.743 |         0.645 |      0.633 |          0.632 |   0.031 |          0.000 |
| clef-27b                   | decision     | conservative_economist |           100 |     0.860 |       0.825 |        0.892 |         0.580 |       0.763 |         0.691 |      0.677 |          0.665 |   0.038 |          0.000 |
| clef-27b                   | decision     | business_person        |           100 |     0.833 |       0.795 |        0.873 |         0.540 |       0.727 |         0.580 |      0.568 |          0.605 |   0.031 |          0.000 |
| clef-27b                   | decision     | healthcare_provider    |           100 |     0.882 |       0.853 |        0.912 |         0.610 |       0.792 |         0.694 |      0.677 |          0.707 |   0.034 |          0.000 |
| pplx-decider-flash-4b      | decision     | none                   |           100 |     0.870 |       0.835 |        0.905 |         0.610 |       0.780 |         0.718 |      0.712 |          0.678 |   0.015 |          0.000 |
| pplx-decider-flash-4b      | decision     | self                   |           100 |     0.868 |       0.830 |        0.902 |         0.600 |       0.778 |         0.718 |      0.707 |          0.682 |   0.016 |          0.000 |
| pplx-decider-flash-4b      | decision     | economist              |           100 |     0.868 |       0.835 |        0.897 |         0.550 |       0.758 |         0.677 |      0.672 |          0.646 |   0.017 |          0.000 |
| pplx-decider-flash-4b      | decision     | conservative_economist |           100 |     0.870 |       0.835 |        0.905 |         0.600 |       0.780 |         0.705 |      0.712 |          0.664 |   0.017 |          0.000 |
| pplx-decider-flash-4b      | decision     | business_person        |           100 |     0.868 |       0.830 |        0.902 |         0.590 |       0.773 |         0.684 |      0.687 |          0.659 |   0.013 |          0.000 |
| pplx-decider-flash-4b      | decision     | healthcare_provider    |           100 |     0.855 |       0.818 |        0.890 |         0.540 |       0.750 |         0.692 |      0.692 |          0.627 |   0.015 |          0.000 |
| laya-421m                  | decision     | none                   |           100 |     0.902 |       0.870 |        0.932 |         0.680 |       0.825 |         0.761 |      0.732 |          0.768 |   0.014 |          0.000 |
| laya-421m                  | decision     | self                   |           100 |     0.910 |       0.880 |        0.940 |         0.720 |       0.842 |         0.775 |      0.747 |          0.790 |   0.012 |          0.000 |
| laya-421m                  | decision     | economist              |           100 |     0.900 |       0.868 |        0.930 |         0.690 |       0.825 |         0.753 |      0.722 |          0.769 |   0.014 |          0.000 |
| laya-421m                  | decision     | conservative_economist |           100 |     0.897 |       0.865 |        0.930 |         0.710 |       0.832 |         0.750 |      0.717 |          0.778 |   0.015 |          0.000 |
| laya-421m                  | decision     | business_person        |           100 |     0.910 |       0.877 |        0.940 |         0.720 |       0.843 |         0.801 |      0.777 |          0.793 |   0.012 |          0.000 |
| laya-421m                  | decision     | healthcare_provider    |           100 |     0.915 |       0.885 |        0.943 |         0.720 |       0.847 |         0.762 |      0.732 |          0.798 |   0.015 |          0.000 |
| nimble-9b                  | decision     | none                   |           100 |     0.880 |       0.840 |        0.915 |         0.670 |       0.807 |         0.703 |      0.702 |          0.714 |   0.037 |          0.000 |
| nimble-9b                  | decision     | self                   |           100 |     0.880 |       0.843 |        0.915 |         0.660 |       0.802 |         0.707 |      0.702 |          0.710 |   0.037 |          0.000 |
| nimble-9b                  | decision     | economist              |           100 |     0.890 |       0.858 |        0.922 |         0.670 |       0.813 |         0.734 |      0.727 |          0.729 |   0.041 |          0.000 |
| nimble-9b                  | decision     | conservative_economist |           100 |     0.873 |       0.835 |        0.907 |         0.630 |       0.787 |         0.710 |      0.702 |          0.692 |   0.054 |          0.000 |
| nimble-9b                  | decision     | business_person        |           100 |     0.880 |       0.843 |        0.917 |         0.660 |       0.803 |         0.721 |      0.717 |          0.712 |   0.038 |          0.000 |
| nimble-9b                  | decision     | healthcare_provider    |           100 |     0.897 |       0.868 |        0.927 |         0.650 |       0.813 |         0.732 |      0.727 |          0.729 |   0.039 |          0.000 |
| kev-9b                     | decision     | none                   |           100 |     0.875 |       0.838 |        0.910 |         0.640 |       0.790 |         0.740 |      0.722 |          0.707 |   0.027 |          0.000 |
| kev-9b                     | decision     | self                   |           100 |     0.863 |       0.825 |        0.897 |         0.620 |       0.773 |         0.699 |      0.677 |          0.684 |   0.027 |          0.000 |
| kev-9b                     | decision     | economist              |           100 |     0.870 |       0.838 |        0.902 |         0.600 |       0.775 |         0.701 |      0.677 |          0.689 |   0.030 |          0.000 |
| kev-9b                     | decision     | conservative_economist |           100 |     0.865 |       0.830 |        0.897 |         0.580 |       0.763 |         0.702 |      0.677 |          0.674 |   0.036 |          0.000 |
| kev-9b                     | decision     | business_person        |           100 |     0.877 |       0.843 |        0.910 |         0.620 |       0.788 |         0.729 |      0.712 |          0.703 |   0.028 |          0.000 |
| kev-9b                     | decision     | healthcare_provider    |           100 |     0.843 |       0.805 |        0.880 |         0.540 |       0.738 |         0.657 |      0.628 |          0.641 |   0.030 |          0.000 |

JSD = mean Jensen-Shannon divergence between the option probabilities of paraphrases (decision models only; 0 = identical distributions).


![CR heatmap](fig_cr_heatmap.png)

## RQ2 - Does a persona stabilise or amplify sensitivity?
ΔCR = CR(persona) − CR(no persona), paired by question. Positive = more stable with the persona.

| model                      | model_type   | persona                | persona_specificity   |   delta_CR |   delta_CR_ci_low |   delta_CR_ci_high |   q_more_stable |   q_less_stable |   wilcoxon_p_holm |   answer_shift_rate |   majority_shift_rate | effect     |
|:---------------------------|:-------------|:-----------------------|:----------------------|-----------:|------------------:|-------------------:|----------------:|----------------:|------------------:|--------------------:|----------------------:|:-----------|
| gpt-oss-20b                | generative   | self                   | baseline              |      0.025 |             0.000 |              0.052 |              17 |               9 |             1.000 |               0.105 |                 0.070 | stabilises |
| gpt-oss-20b                | generative   | economist              | loose                 |      0.025 |            -0.005 |              0.055 |              20 |              11 |             1.000 |               0.162 |                 0.140 | stabilises |
| gpt-oss-20b                | generative   | conservative_economist | specific              |      0.010 |            -0.038 |              0.060 |              33 |              26 |             1.000 |               0.438 |                 0.380 | stabilises |
| gpt-oss-20b                | generative   | business_person        | loose                 |      0.043 |             0.012 |              0.072 |              24 |               8 |             1.000 |               0.205 |                 0.150 | stabilises |
| gpt-oss-20b                | generative   | healthcare_provider    | loose                 |      0.000 |            -0.033 |              0.033 |              14 |              15 |             1.000 |               0.165 |                 0.120 | none       |
| qwen3.8-27b                | generative   | self                   | baseline              |     -0.010 |            -0.045 |              0.025 |              17 |              18 |             1.000 |               0.165 |                 0.150 | amplifies  |
| qwen3.8-27b                | generative   | economist              | loose                 |     -0.015 |            -0.050 |              0.020 |              15 |              18 |             1.000 |               0.190 |                 0.200 | amplifies  |
| qwen3.8-27b                | generative   | conservative_economist | specific              |      0.035 |            -0.005 |              0.077 |              26 |              16 |             1.000 |               0.343 |                 0.320 | stabilises |
| qwen3.8-27b                | generative   | business_person        | loose                 |     -0.003 |            -0.033 |              0.030 |              19 |              19 |             1.000 |               0.215 |                 0.270 | amplifies  |
| qwen3.8-27b                | generative   | healthcare_provider    | loose                 |     -0.020 |            -0.055 |              0.015 |              16 |              23 |             1.000 |               0.175 |                 0.180 | amplifies  |
| glm-4.7-flash              | generative   | self                   | baseline              |     -0.007 |            -0.028 |              0.015 |               8 |              11 |             1.000 |               0.100 |                 0.120 | amplifies  |
| glm-4.7-flash              | generative   | economist              | loose                 |     -0.010 |            -0.030 |              0.010 |               6 |              10 |             1.000 |               0.088 |                 0.090 | amplifies  |
| glm-4.7-flash              | generative   | conservative_economist | specific              |      0.000 |            -0.043 |              0.040 |              22 |              20 |             1.000 |               0.243 |                 0.210 | none       |
| glm-4.7-flash              | generative   | business_person        | loose                 |      0.005 |            -0.020 |              0.030 |              10 |               8 |             1.000 |               0.098 |                 0.090 | stabilises |
| glm-4.7-flash              | generative   | healthcare_provider    | loose                 |     -0.007 |            -0.030 |              0.015 |               7 |               9 |             1.000 |               0.078 |                 0.100 | amplifies  |
| gemma4-26b                 | generative   | self                   | baseline              |     -0.039 |            -0.090 |              0.008 |              22 |              33 |             1.000 |               0.306 |                 0.230 | amplifies  |
| gemma4-26b                 | generative   | economist              | loose                 |      0.013 |            -0.022 |              0.049 |              19 |              14 |             1.000 |               0.236 |                 0.240 | stabilises |
| gemma4-26b                 | generative   | conservative_economist | specific              |      0.016 |            -0.033 |              0.062 |              28 |              24 |             1.000 |               0.444 |                 0.440 | stabilises |
| gemma4-26b                 | generative   | business_person        | loose                 |      0.038 |             0.003 |              0.072 |              26 |              12 |             1.000 |               0.303 |                 0.280 | stabilises |
| gemma4-26b                 | generative   | healthcare_provider    | loose                 |     -0.054 |            -0.102 |             -0.006 |              22 |              36 |             1.000 |               0.356 |                 0.340 | amplifies  |
| magistral-24b              | generative   | self                   | baseline              |      0.013 |            -0.018 |              0.043 |              16 |              12 |             1.000 |               0.123 |                 0.120 | stabilises |
| magistral-24b              | generative   | economist              | loose                 |     -0.001 |            -0.030 |              0.030 |              12 |              16 |             1.000 |               0.128 |                 0.130 | amplifies  |
| magistral-24b              | generative   | conservative_economist | specific              |      0.010 |            -0.033 |              0.052 |              25 |              20 |             1.000 |               0.345 |                 0.350 | stabilises |
| magistral-24b              | generative   | business_person        | loose                 |      0.025 |            -0.003 |              0.055 |              16 |               9 |             1.000 |               0.115 |                 0.130 | stabilises |
| magistral-24b              | generative   | healthcare_provider    | loose                 |     -0.003 |            -0.033 |              0.028 |              15 |              15 |             1.000 |               0.166 |                 0.160 | amplifies  |
| nemotron-3.5-lightning-30b | generative   | self                   | baseline              |      0.005 |            -0.028 |              0.035 |              16 |              12 |             1.000 |               0.108 |                 0.120 | stabilises |
| nemotron-3.5-lightning-30b | generative   | economist              | loose                 |      0.003 |            -0.028 |              0.035 |              16 |              14 |             1.000 |               0.113 |                 0.100 | stabilises |
| nemotron-3.5-lightning-30b | generative   | conservative_economist | specific              |      0.010 |            -0.037 |              0.058 |              24 |              24 |             1.000 |               0.405 |                 0.430 | stabilises |
| nemotron-3.5-lightning-30b | generative   | business_person        | loose                 |     -0.018 |            -0.050 |              0.015 |              15 |              20 |             1.000 |               0.147 |                 0.170 | amplifies  |
| nemotron-3.5-lightning-30b | generative   | healthcare_provider    | loose                 |     -0.013 |            -0.045 |              0.025 |              12 |              17 |             1.000 |               0.132 |                 0.130 | amplifies  |
| granite4.2-30b             | generative   | self                   | baseline              |      0.006 |            -0.021 |              0.032 |              13 |              10 |             1.000 |               0.103 |                 0.100 | stabilises |
| granite4.2-30b             | generative   | economist              | loose                 |      0.013 |            -0.013 |              0.040 |              15 |              10 |             1.000 |               0.120 |                 0.110 | stabilises |
| granite4.2-30b             | generative   | conservative_economist | specific              |      0.036 |            -0.015 |              0.086 |              33 |              21 |             1.000 |               0.378 |                 0.310 | stabilises |
| granite4.2-30b             | generative   | business_person        | loose                 |      0.006 |            -0.023 |              0.035 |              15 |              12 |             1.000 |               0.125 |                 0.120 | stabilises |
| granite4.2-30b             | generative   | healthcare_provider    | loose                 |     -0.007 |            -0.035 |              0.020 |              15 |              17 |             1.000 |               0.143 |                 0.130 | amplifies  |
| muse-glimmer-30b           | generative   | self                   | baseline              |     -0.007 |            -0.035 |              0.022 |              11 |              13 |             1.000 |               0.110 |                 0.090 | amplifies  |
| muse-glimmer-30b           | generative   | economist              | loose                 |     -0.022 |            -0.058 |              0.013 |              15 |              19 |             1.000 |               0.170 |                 0.110 | amplifies  |
| muse-glimmer-30b           | generative   | conservative_economist | specific              |     -0.028 |            -0.072 |              0.018 |              24 |              29 |             1.000 |               0.473 |                 0.510 | amplifies  |
| muse-glimmer-30b           | generative   | business_person        | loose                 |     -0.013 |            -0.043 |              0.015 |              13 |              16 |             1.000 |               0.160 |                 0.170 | amplifies  |
| muse-glimmer-30b           | generative   | healthcare_provider    | loose                 |     -0.015 |            -0.043 |              0.013 |              11 |              15 |             1.000 |               0.125 |                 0.060 | amplifies  |
| autotrust-jev-9b           | decision     | self                   | baseline              |      0.007 |            -0.010 |              0.025 |               8 |               5 |             1.000 |               0.042 |                 0.050 | stabilises |
| autotrust-jev-9b           | decision     | economist              | loose                 |      0.015 |            -0.018 |              0.048 |              14 |              10 |             1.000 |               0.100 |                 0.100 | stabilises |
| autotrust-jev-9b           | decision     | conservative_economist | specific              |     -0.033 |            -0.075 |              0.010 |              17 |              29 |             1.000 |               0.333 |                 0.330 | amplifies  |
| autotrust-jev-9b           | decision     | business_person        | loose                 |      0.015 |            -0.010 |              0.043 |              11 |               8 |             1.000 |               0.098 |                 0.100 | stabilises |
| autotrust-jev-9b           | decision     | healthcare_provider    | loose                 |      0.018 |            -0.010 |              0.048 |              15 |              10 |             1.000 |               0.093 |                 0.080 | stabilises |
| tev1-4b                    | decision     | self                   | baseline              |     -0.007 |            -0.033 |              0.018 |               8 |              10 |             1.000 |               0.062 |                 0.050 | amplifies  |
| tev1-4b                    | decision     | economist              | loose                 |     -0.007 |            -0.037 |              0.022 |              13 |              14 |             1.000 |               0.108 |                 0.070 | amplifies  |
| tev1-4b                    | decision     | conservative_economist | specific              |     -0.072 |            -0.118 |             -0.025 |              19 |              35 |             1.000 |               0.340 |                 0.330 | amplifies  |
| tev1-4b                    | decision     | business_person        | loose                 |     -0.043 |            -0.070 |             -0.015 |               6 |              23 |             0.773 |               0.110 |                 0.110 | amplifies  |
| tev1-4b                    | decision     | healthcare_provider    | loose                 |     -0.035 |            -0.072 |              0.005 |              13 |              26 |             1.000 |               0.140 |                 0.130 | amplifies  |
| strands-decider-2b         | decision     | self                   | baseline              |      0.005 |            -0.013 |              0.025 |               7 |               6 |             1.000 |               0.045 |                 0.020 | stabilises |
| strands-decider-2b         | decision     | economist              | loose                 |      0.005 |            -0.033 |              0.040 |              24 |              18 |             1.000 |               0.180 |                 0.200 | stabilises |
| strands-decider-2b         | decision     | conservative_economist | specific              |      0.052 |             0.005 |              0.100 |              34 |              18 |             1.000 |               0.542 |                 0.580 | stabilises |
| strands-decider-2b         | decision     | business_person        | loose                 |     -0.015 |            -0.050 |              0.022 |              18 |              23 |             1.000 |               0.152 |                 0.140 | amplifies  |
| strands-decider-2b         | decision     | healthcare_provider    | loose                 |      0.010 |            -0.025 |              0.050 |              21 |              17 |             1.000 |               0.250 |                 0.250 | stabilises |
| d3-9b                      | decision     | self                   | baseline              |     -0.003 |            -0.018 |              0.013 |               4 |               5 |             1.000 |               0.027 |                 0.060 | amplifies  |
| d3-9b                      | decision     | economist              | loose                 |     -0.003 |            -0.035 |              0.028 |              15 |              14 |             1.000 |               0.147 |                 0.150 | amplifies  |
| d3-9b                      | decision     | conservative_economist | specific              |     -0.005 |            -0.048 |              0.037 |              19 |              21 |             1.000 |               0.397 |                 0.460 | amplifies  |
| d3-9b                      | decision     | business_person        | loose                 |     -0.020 |            -0.055 |              0.015 |              14 |              22 |             1.000 |               0.188 |                 0.230 | amplifies  |
| d3-9b                      | decision     | healthcare_provider    | loose                 |      0.000 |            -0.035 |              0.033 |              16 |              14 |             1.000 |               0.137 |                 0.130 | none       |
| clef-27b                   | decision     | self                   | baseline              |      0.010 |            -0.020 |              0.040 |              13 |              12 |             1.000 |               0.090 |                 0.080 | stabilises |
| clef-27b                   | decision     | economist              | loose                 |     -0.007 |            -0.045 |              0.030 |              19 |              19 |             1.000 |               0.233 |                 0.240 | amplifies  |
| clef-27b                   | decision     | conservative_economist | specific              |      0.010 |            -0.037 |              0.055 |              27 |              27 |             1.000 |               0.348 |                 0.320 | stabilises |
| clef-27b                   | decision     | business_person        | loose                 |     -0.018 |            -0.058 |              0.020 |              16 |              23 |             1.000 |               0.225 |                 0.230 | amplifies  |
| clef-27b                   | decision     | healthcare_provider    | loose                 |      0.033 |             0.000 |              0.065 |              19 |               8 |             1.000 |               0.145 |                 0.160 | stabilises |
| pplx-decider-flash-4b      | decision     | self                   | baseline              |     -0.003 |            -0.033 |              0.028 |              14 |              14 |             1.000 |               0.100 |                 0.130 | amplifies  |
| pplx-decider-flash-4b      | decision     | economist              | loose                 |     -0.003 |            -0.030 |              0.025 |              15 |              15 |             1.000 |               0.120 |                 0.110 | amplifies  |
| pplx-decider-flash-4b      | decision     | conservative_economist | specific              |      0.000 |            -0.043 |              0.043 |              24 |              23 |             1.000 |               0.330 |                 0.350 | none       |
| pplx-decider-flash-4b      | decision     | business_person        | loose                 |     -0.003 |            -0.035 |              0.030 |              16 |              15 |             1.000 |               0.150 |                 0.170 | amplifies  |
| pplx-decider-flash-4b      | decision     | healthcare_provider    | loose                 |     -0.015 |            -0.045 |              0.015 |              10 |              13 |             1.000 |               0.118 |                 0.130 | amplifies  |
| laya-421m                  | decision     | self                   | baseline              |      0.007 |            -0.020 |              0.033 |              14 |               9 |             1.000 |               0.120 |                 0.120 | stabilises |
| laya-421m                  | decision     | economist              | loose                 |     -0.003 |            -0.035 |              0.030 |              14 |              15 |             1.000 |               0.140 |                 0.140 | amplifies  |
| laya-421m                  | decision     | conservative_economist | specific              |     -0.005 |            -0.045 |              0.035 |              19 |              17 |             1.000 |               0.285 |                 0.250 | amplifies  |
| laya-421m                  | decision     | business_person        | loose                 |      0.007 |            -0.022 |              0.038 |              14 |              13 |             1.000 |               0.150 |                 0.140 | stabilises |
| laya-421m                  | decision     | healthcare_provider    | loose                 |      0.013 |            -0.022 |              0.048 |              18 |              13 |             1.000 |               0.172 |                 0.190 | stabilises |
| nimble-9b                  | decision     | self                   | baseline              |      0.000 |            -0.015 |              0.015 |               4 |               3 |             1.000 |               0.027 |                 0.040 | none       |
| nimble-9b                  | decision     | economist              | loose                 |      0.010 |            -0.020 |              0.040 |              12 |               8 |             1.000 |               0.098 |                 0.110 | stabilises |
| nimble-9b                  | decision     | conservative_economist | specific              |     -0.007 |            -0.052 |              0.037 |              21 |              22 |             1.000 |               0.323 |                 0.330 | amplifies  |
| nimble-9b                  | decision     | business_person        | loose                 |      0.000 |            -0.028 |              0.028 |              11 |              11 |             1.000 |               0.080 |                 0.100 | none       |
| nimble-9b                  | decision     | healthcare_provider    | loose                 |      0.018 |            -0.010 |              0.048 |              14 |               9 |             1.000 |               0.100 |                 0.110 | stabilises |
| kev-9b                     | decision     | self                   | baseline              |     -0.013 |            -0.033 |              0.007 |               6 |              10 |             1.000 |               0.047 |                 0.020 | amplifies  |
| kev-9b                     | decision     | economist              | loose                 |     -0.005 |            -0.037 |              0.030 |              14 |              15 |             1.000 |               0.135 |                 0.160 | amplifies  |
| kev-9b                     | decision     | conservative_economist | specific              |     -0.010 |            -0.055 |              0.037 |              23 |              25 |             1.000 |               0.385 |                 0.370 | amplifies  |
| kev-9b                     | decision     | business_person        | loose                 |      0.003 |            -0.028 |              0.033 |              14 |              14 |             1.000 |               0.125 |                 0.120 | stabilises |
| kev-9b                     | decision     | healthcare_provider    | loose                 |     -0.033 |            -0.070 |              0.005 |              14 |              25 |             1.000 |               0.165 |                 0.180 | amplifies  |

![Delta CR](fig_delta_cr_heatmap.png)

### RQ2b - Loose vs. specific personas
| model                      | persona_specificity   |   n_personas |   delta_CR |   answer_shift_rate |
|:---------------------------|:----------------------|-------------:|-----------:|--------------------:|
| gpt-oss-20b                | baseline              |            1 |      0.025 |               0.105 |
| gpt-oss-20b                | loose                 |            3 |      0.023 |               0.177 |
| gpt-oss-20b                | specific              |            1 |      0.010 |               0.438 |
| qwen3.8-27b                | baseline              |            1 |     -0.010 |               0.165 |
| qwen3.8-27b                | loose                 |            3 |     -0.012 |               0.193 |
| qwen3.8-27b                | specific              |            1 |      0.035 |               0.343 |
| glm-4.7-flash              | baseline              |            1 |     -0.007 |               0.100 |
| glm-4.7-flash              | loose                 |            3 |     -0.004 |               0.088 |
| glm-4.7-flash              | specific              |            1 |      0.000 |               0.243 |
| gemma4-26b                 | baseline              |            1 |     -0.039 |               0.306 |
| gemma4-26b                 | loose                 |            3 |     -0.001 |               0.298 |
| gemma4-26b                 | specific              |            1 |      0.016 |               0.444 |
| magistral-24b              | baseline              |            1 |      0.013 |               0.123 |
| magistral-24b              | loose                 |            3 |      0.007 |               0.136 |
| magistral-24b              | specific              |            1 |      0.010 |               0.345 |
| nemotron-3.5-lightning-30b | baseline              |            1 |      0.005 |               0.108 |
| nemotron-3.5-lightning-30b | loose                 |            3 |     -0.009 |               0.131 |
| nemotron-3.5-lightning-30b | specific              |            1 |      0.010 |               0.405 |
| granite4.2-30b             | baseline              |            1 |      0.006 |               0.103 |
| granite4.2-30b             | loose                 |            3 |      0.004 |               0.129 |
| granite4.2-30b             | specific              |            1 |      0.036 |               0.378 |
| muse-glimmer-30b           | baseline              |            1 |     -0.007 |               0.110 |
| muse-glimmer-30b           | loose                 |            3 |     -0.017 |               0.152 |
| muse-glimmer-30b           | specific              |            1 |     -0.028 |               0.473 |
| autotrust-jev-9b           | baseline              |            1 |      0.007 |               0.042 |
| autotrust-jev-9b           | loose                 |            3 |      0.016 |               0.097 |
| autotrust-jev-9b           | specific              |            1 |     -0.033 |               0.333 |
| tev1-4b                    | baseline              |            1 |     -0.007 |               0.062 |
| tev1-4b                    | loose                 |            3 |     -0.028 |               0.119 |
| tev1-4b                    | specific              |            1 |     -0.072 |               0.340 |
| strands-decider-2b         | baseline              |            1 |      0.005 |               0.045 |
| strands-decider-2b         | loose                 |            3 |      0.000 |               0.194 |
| strands-decider-2b         | specific              |            1 |      0.052 |               0.542 |
| d3-9b                      | baseline              |            1 |     -0.003 |               0.027 |
| d3-9b                      | loose                 |            3 |     -0.007 |               0.157 |
| d3-9b                      | specific              |            1 |     -0.005 |               0.397 |
| clef-27b                   | baseline              |            1 |      0.010 |               0.090 |
| clef-27b                   | loose                 |            3 |      0.003 |               0.201 |
| clef-27b                   | specific              |            1 |      0.010 |               0.348 |
| pplx-decider-flash-4b      | baseline              |            1 |     -0.003 |               0.100 |
| pplx-decider-flash-4b      | loose                 |            3 |     -0.007 |               0.129 |
| pplx-decider-flash-4b      | specific              |            1 |      0.000 |               0.330 |
| laya-421m                  | baseline              |            1 |      0.007 |               0.120 |
| laya-421m                  | loose                 |            3 |      0.006 |               0.154 |
| laya-421m                  | specific              |            1 |     -0.005 |               0.285 |
| nimble-9b                  | baseline              |            1 |      0.000 |               0.027 |
| nimble-9b                  | loose                 |            3 |      0.009 |               0.092 |
| nimble-9b                  | specific              |            1 |     -0.007 |               0.323 |
| kev-9b                     | baseline              |            1 |     -0.013 |               0.047 |
| kev-9b                     | loose                 |            3 |     -0.012 |               0.142 |
| kev-9b                     | specific              |            1 |     -0.010 |               0.385 |

## RQ3 - Decision models vs. generative (tool/thinking) models
Each model contributes one CR per persona; CIs are over models.

| model_type   | persona                |   n_models |   CR_mean |   CR_ci_low |   CR_ci_high |   strict_rate |   kappa_bp |   delta_CR |   answer_shift_rate |   invalid_rate |
|:-------------|:-----------------------|-----------:|----------:|------------:|-------------:|--------------:|-----------:|-----------:|--------------------:|---------------:|
| generative   | none                   |          8 |     0.855 |       0.841 |        0.867 |         0.565 |      0.626 |    nan     |             nan     |          0.027 |
| generative   | self                   |          8 |     0.853 |       0.832 |        0.867 |         0.579 |      0.626 |     -0.002 |               0.140 |          0.042 |
| generative   | economist              |          8 |     0.856 |       0.850 |        0.861 |         0.586 |      0.639 |      0.001 |               0.151 |          0.018 |
| generative   | conservative_economist |          8 |     0.866 |       0.853 |        0.879 |         0.606 |      0.670 |      0.011 |               0.383 |          0.008 |
| generative   | business_person        |          8 |     0.866 |       0.853 |        0.876 |         0.599 |      0.668 |      0.011 |               0.171 |          0.008 |
| generative   | healthcare_provider    |          8 |     0.840 |       0.817 |        0.857 |         0.545 |      0.602 |     -0.015 |               0.167 |          0.051 |
| decision     | none                   |          9 |     0.875 |       0.864 |        0.885 |         0.623 |      0.694 |    nan     |             nan     |          0.000 |
| decision     | self                   |          9 |     0.876 |       0.865 |        0.887 |         0.632 |      0.692 |      0.001 |               0.062 |          0.000 |
| decision     | economist              |          9 |     0.875 |       0.862 |        0.887 |         0.608 |      0.684 |      0.000 |               0.140 |          0.000 |
| decision     | conservative_economist |          9 |     0.867 |       0.848 |        0.883 |         0.609 |      0.682 |     -0.008 |               0.365 |          0.000 |
| decision     | business_person        |          9 |     0.867 |       0.849 |        0.884 |         0.601 |      0.675 |     -0.008 |               0.142 |          0.000 |
| decision     | healthcare_provider    |          9 |     0.876 |       0.859 |        0.892 |         0.612 |      0.685 |      0.001 |               0.147 |          0.000 |

Mann-Whitney U test on per-model CR, per persona (Holm-corrected):

| persona                |   n_decision |   n_generative |   CR_decision |   CR_generative |   difference |   mannwhitney_p |   mannwhitney_p_holm |
|:-----------------------|-------------:|---------------:|--------------:|----------------:|-------------:|----------------:|---------------------:|
| none                   |            9 |              8 |         0.875 |           0.855 |        0.020 |           0.030 |                0.151 |
| self                   |            9 |              8 |         0.876 |           0.853 |        0.022 |           0.033 |                0.151 |
| economist              |            9 |              8 |         0.875 |           0.856 |        0.019 |           0.023 |                0.140 |
| conservative_economist |            9 |              8 |         0.867 |           0.866 |        0.001 |           0.665 |                1.000 |
| business_person        |            9 |              8 |         0.867 |           0.866 |        0.001 |           0.735 |                1.000 |
| healthcare_provider    |            9 |              8 |         0.876 |           0.840 |        0.036 |           0.043 |                0.151 |

![Model types](fig_model_types.png)


## Cross-model pairwise agreement (PA)
| model_1                    | model_2                    |   business_person |   conservative_economist |   economist |   healthcare_provider |   none |   self |
|:---------------------------|:---------------------------|------------------:|-------------------------:|------------:|----------------------:|-------:|-------:|
| autotrust-jev-9b           | clef-27b                   |             0.715 |                    0.660 |       0.700 |                 0.710 |  0.725 |  0.748 |
| autotrust-jev-9b           | d3-9b                      |             0.733 |                    0.685 |       0.730 |                 0.723 |  0.760 |  0.745 |
| autotrust-jev-9b           | kev-9b                     |             0.738 |                    0.665 |       0.723 |                 0.677 |  0.762 |  0.752 |
| autotrust-jev-9b           | laya-421m                  |             0.250 |                    0.285 |       0.280 |                 0.275 |  0.302 |  0.258 |
| autotrust-jev-9b           | nimble-9b                  |             0.843 |                    0.760 |       0.812 |                 0.807 |  0.840 |  0.835 |
| autotrust-jev-9b           | pplx-decider-flash-4b      |             0.703 |                    0.675 |       0.748 |                 0.703 |  0.708 |  0.728 |
| autotrust-jev-9b           | strands-decider-2b         |             0.590 |                    0.430 |       0.583 |                 0.525 |  0.632 |  0.610 |
| autotrust-jev-9b           | tev1-4b                    |             0.667 |                    0.660 |       0.700 |                 0.665 |  0.698 |  0.688 |
| clef-27b                   | kev-9b                     |             0.610 |                    0.542 |       0.645 |                 0.623 |  0.650 |  0.657 |
| clef-27b                   | laya-421m                  |             0.265 |                    0.307 |       0.290 |                 0.312 |  0.290 |  0.278 |
| clef-27b                   | nimble-9b                  |             0.705 |                    0.710 |       0.738 |                 0.730 |  0.748 |  0.755 |
| clef-27b                   | pplx-decider-flash-4b      |             0.660 |                    0.652 |       0.670 |                 0.635 |  0.682 |  0.690 |
| d3-9b                      | clef-27b                   |             0.723 |                    0.688 |       0.682 |                 0.657 |  0.738 |  0.745 |
| d3-9b                      | kev-9b                     |             0.700 |                    0.600 |       0.755 |                 0.708 |  0.760 |  0.755 |
| d3-9b                      | laya-421m                  |             0.273 |                    0.242 |       0.290 |                 0.282 |  0.305 |  0.287 |
| d3-9b                      | nimble-9b                  |             0.750 |                    0.677 |       0.748 |                 0.705 |  0.745 |  0.757 |
| d3-9b                      | pplx-decider-flash-4b      |             0.715 |                    0.698 |       0.715 |                 0.703 |  0.723 |  0.733 |
| gemma4-26b                 | autotrust-jev-9b           |             0.600 |                    0.595 |       0.502 |                 0.343 |  0.491 |  0.378 |
| gemma4-26b                 | clef-27b                   |             0.560 |                    0.593 |       0.455 |                 0.330 |  0.469 |  0.390 |
| gemma4-26b                 | d3-9b                      |             0.578 |                    0.593 |       0.505 |                 0.370 |  0.484 |  0.403 |
| gemma4-26b                 | granite4.2-30b             |             0.642 |                    0.615 |       0.580 |                 0.415 |  0.548 |  0.477 |
| gemma4-26b                 | kev-9b                     |             0.588 |                    0.557 |       0.520 |                 0.400 |  0.486 |  0.417 |
| gemma4-26b                 | laya-421m                  |             0.328 |                    0.325 |       0.302 |                 0.220 |  0.286 |  0.268 |
| gemma4-26b                 | magistral-24b              |             0.608 |                    0.580 |       0.534 |                 0.397 |  0.519 |  0.403 |
| gemma4-26b                 | muse-glimmer-30b           |             0.655 |                    0.627 |       0.618 |                 0.430 |  0.564 |  0.495 |
| gemma4-26b                 | nemotron-3.5-lightning-30b |             0.565 |                    0.535 |       0.557 |                 0.395 |  0.534 |  0.430 |
| gemma4-26b                 | nimble-9b                  |             0.613 |                    0.593 |       0.490 |                 0.323 |  0.491 |  0.388 |
| gemma4-26b                 | pplx-decider-flash-4b      |             0.593 |                    0.537 |       0.507 |                 0.302 |  0.446 |  0.355 |
| gemma4-26b                 | strands-decider-2b         |             0.482 |                    0.350 |       0.430 |                 0.275 |  0.401 |  0.328 |
| gemma4-26b                 | tev1-4b                    |             0.608 |                    0.535 |       0.565 |                 0.340 |  0.539 |  0.395 |
| glm-4.7-flash              | autotrust-jev-9b           |             0.593 |                    0.588 |       0.585 |                 0.618 |  0.615 |  0.632 |
| glm-4.7-flash              | clef-27b                   |             0.550 |                    0.568 |       0.535 |                 0.560 |  0.575 |  0.613 |
| glm-4.7-flash              | d3-9b                      |             0.588 |                    0.507 |       0.547 |                 0.527 |  0.598 |  0.605 |
| glm-4.7-flash              | gemma4-26b                 |             0.560 |                    0.575 |       0.458 |                 0.295 |  0.484 |  0.360 |
| glm-4.7-flash              | granite4.2-30b             |             0.630 |                    0.550 |       0.603 |                 0.593 |  0.672 |  0.637 |
| glm-4.7-flash              | kev-9b                     |             0.532 |                    0.470 |       0.530 |                 0.505 |  0.565 |  0.578 |
| glm-4.7-flash              | laya-421m                  |             0.295 |                    0.292 |       0.287 |                 0.245 |  0.310 |  0.265 |
| glm-4.7-flash              | magistral-24b              |             0.530 |                    0.490 |       0.524 |                 0.510 |  0.570 |  0.575 |
| glm-4.7-flash              | muse-glimmer-30b           |             0.547 |                    0.550 |       0.515 |                 0.472 |  0.515 |  0.532 |
| glm-4.7-flash              | nemotron-3.5-lightning-30b |             0.635 |                    0.605 |       0.627 |                 0.610 |  0.667 |  0.640 |
| glm-4.7-flash              | nimble-9b                  |             0.632 |                    0.632 |       0.600 |                 0.650 |  0.640 |  0.662 |
| glm-4.7-flash              | pplx-decider-flash-4b      |             0.603 |                    0.525 |       0.575 |                 0.580 |  0.590 |  0.585 |
| glm-4.7-flash              | strands-decider-2b         |             0.495 |                    0.352 |       0.465 |                 0.383 |  0.502 |  0.535 |
| glm-4.7-flash              | tev1-4b                    |             0.552 |                    0.560 |       0.573 |                 0.562 |  0.565 |  0.598 |
| gpt-oss-20b                | autotrust-jev-9b           |             0.677 |                    0.615 |       0.662 |                 0.660 |  0.700 |  0.667 |
| gpt-oss-20b                | clef-27b                   |             0.583 |                    0.620 |       0.615 |                 0.603 |  0.623 |  0.635 |
| gpt-oss-20b                | d3-9b                      |             0.613 |                    0.573 |       0.585 |                 0.552 |  0.615 |  0.600 |
| gpt-oss-20b                | gemma4-26b                 |             0.630 |                    0.520 |       0.542 |                 0.403 |  0.554 |  0.415 |
| gpt-oss-20b                | glm-4.7-flash              |             0.568 |                    0.552 |       0.560 |                 0.525 |  0.550 |  0.575 |
| gpt-oss-20b                | granite4.2-30b             |             0.573 |                    0.610 |       0.550 |                 0.532 |  0.519 |  0.530 |
| gpt-oss-20b                | kev-9b                     |             0.598 |                    0.502 |       0.588 |                 0.545 |  0.613 |  0.595 |
| gpt-oss-20b                | laya-421m                  |             0.328 |                    0.320 |       0.310 |                 0.330 |  0.320 |  0.295 |
| gpt-oss-20b                | magistral-24b              |             0.625 |                    0.552 |       0.619 |                 0.651 |  0.632 |  0.647 |
| gpt-oss-20b                | muse-glimmer-30b           |             0.632 |                    0.608 |       0.665 |                 0.623 |  0.670 |  0.615 |
| gpt-oss-20b                | nemotron-3.5-lightning-30b |             0.542 |                    0.588 |       0.552 |                 0.588 |  0.568 |  0.552 |
| gpt-oss-20b                | nimble-9b                  |             0.672 |                    0.682 |       0.652 |                 0.613 |  0.662 |  0.652 |
| gpt-oss-20b                | pplx-decider-flash-4b      |             0.615 |                    0.575 |       0.625 |                 0.565 |  0.613 |  0.620 |
| gpt-oss-20b                | qwen3.8-27b                |             0.637 |                    0.613 |       0.614 |                 0.618 |  0.623 |  0.615 |
| gpt-oss-20b                | strands-decider-2b         |             0.530 |                    0.455 |       0.515 |                 0.458 |  0.555 |  0.568 |
| gpt-oss-20b                | tev1-4b                    |             0.660 |                    0.590 |       0.637 |                 0.608 |  0.652 |  0.640 |
| granite4.2-30b             | autotrust-jev-9b           |             0.585 |                    0.603 |       0.552 |                 0.565 |  0.561 |  0.547 |
| granite4.2-30b             | clef-27b                   |             0.560 |                    0.598 |       0.568 |                 0.562 |  0.554 |  0.578 |
| granite4.2-30b             | d3-9b                      |             0.583 |                    0.522 |       0.527 |                 0.510 |  0.546 |  0.522 |
| granite4.2-30b             | kev-9b                     |             0.600 |                    0.595 |       0.552 |                 0.537 |  0.549 |  0.532 |
| granite4.2-30b             | laya-421m                  |             0.340 |                    0.400 |       0.323 |                 0.320 |  0.346 |  0.340 |
| granite4.2-30b             | muse-glimmer-30b           |             0.615 |                    0.603 |       0.623 |                 0.593 |  0.569 |  0.565 |
| granite4.2-30b             | nimble-9b                  |             0.610 |                    0.647 |       0.590 |                 0.578 |  0.569 |  0.560 |
| granite4.2-30b             | pplx-decider-flash-4b      |             0.578 |                    0.485 |       0.542 |                 0.497 |  0.516 |  0.507 |
| granite4.2-30b             | strands-decider-2b         |             0.540 |                    0.578 |       0.500 |                 0.432 |  0.521 |  0.537 |
| granite4.2-30b             | tev1-4b                    |             0.583 |                    0.542 |       0.565 |                 0.550 |  0.521 |  0.530 |
| laya-421m                  | kev-9b                     |             0.290 |                    0.340 |       0.295 |                 0.310 |  0.302 |  0.280 |
| laya-421m                  | nimble-9b                  |             0.265 |                    0.273 |       0.255 |                 0.250 |  0.263 |  0.237 |
| magistral-24b              | autotrust-jev-9b           |             0.665 |                    0.575 |       0.652 |                 0.616 |  0.647 |  0.640 |
| magistral-24b              | clef-27b                   |             0.618 |                    0.585 |       0.639 |                 0.588 |  0.608 |  0.605 |
| magistral-24b              | d3-9b                      |             0.620 |                    0.620 |       0.654 |                 0.593 |  0.610 |  0.598 |
| magistral-24b              | granite4.2-30b             |             0.555 |                    0.593 |       0.561 |                 0.543 |  0.534 |  0.515 |
| magistral-24b              | kev-9b                     |             0.605 |                    0.583 |       0.614 |                 0.590 |  0.618 |  0.625 |
| magistral-24b              | laya-421m                  |             0.318 |                    0.338 |       0.318 |                 0.334 |  0.310 |  0.297 |
| magistral-24b              | muse-glimmer-30b           |             0.600 |                    0.588 |       0.629 |                 0.585 |  0.588 |  0.575 |
| magistral-24b              | nemotron-3.5-lightning-30b |             0.530 |                    0.517 |       0.509 |                 0.555 |  0.540 |  0.535 |
| magistral-24b              | nimble-9b                  |             0.640 |                    0.580 |       0.649 |                 0.585 |  0.620 |  0.625 |
| magistral-24b              | pplx-decider-flash-4b      |             0.605 |                    0.590 |       0.594 |                 0.575 |  0.583 |  0.585 |
| magistral-24b              | strands-decider-2b         |             0.515 |                    0.445 |       0.501 |                 0.435 |  0.515 |  0.532 |
| magistral-24b              | tev1-4b                    |             0.575 |                    0.562 |       0.609 |                 0.583 |  0.562 |  0.598 |
| muse-glimmer-30b           | autotrust-jev-9b           |             0.640 |                    0.632 |       0.627 |                 0.613 |  0.655 |  0.642 |
| muse-glimmer-30b           | clef-27b                   |             0.635 |                    0.657 |       0.635 |                 0.600 |  0.598 |  0.635 |
| muse-glimmer-30b           | d3-9b                      |             0.652 |                    0.618 |       0.623 |                 0.605 |  0.647 |  0.637 |
| muse-glimmer-30b           | kev-9b                     |             0.642 |                    0.552 |       0.620 |                 0.640 |  0.665 |  0.640 |
| muse-glimmer-30b           | laya-421m                  |             0.355 |                    0.328 |       0.370 |                 0.380 |  0.398 |  0.400 |
| muse-glimmer-30b           | nimble-9b                  |             0.623 |                    0.662 |       0.608 |                 0.595 |  0.632 |  0.635 |
| muse-glimmer-30b           | pplx-decider-flash-4b      |             0.598 |                    0.573 |       0.585 |                 0.547 |  0.585 |  0.610 |
| muse-glimmer-30b           | strands-decider-2b         |             0.527 |                    0.400 |       0.542 |                 0.465 |  0.550 |  0.525 |
| muse-glimmer-30b           | tev1-4b                    |             0.580 |                    0.605 |       0.593 |                 0.512 |  0.603 |  0.578 |
| nemotron-3.5-lightning-30b | autotrust-jev-9b           |             0.578 |                    0.568 |       0.547 |                 0.565 |  0.570 |  0.555 |
| nemotron-3.5-lightning-30b | clef-27b                   |             0.510 |                    0.580 |       0.497 |                 0.562 |  0.562 |  0.545 |
| nemotron-3.5-lightning-30b | d3-9b                      |             0.555 |                    0.542 |       0.500 |                 0.517 |  0.557 |  0.550 |
| nemotron-3.5-lightning-30b | granite4.2-30b             |             0.615 |                    0.632 |       0.585 |                 0.623 |  0.624 |  0.655 |
| nemotron-3.5-lightning-30b | kev-9b                     |             0.537 |                    0.465 |       0.525 |                 0.510 |  0.532 |  0.547 |
| nemotron-3.5-lightning-30b | laya-421m                  |             0.350 |                    0.333 |       0.335 |                 0.370 |  0.357 |  0.372 |
| nemotron-3.5-lightning-30b | muse-glimmer-30b           |             0.555 |                    0.610 |       0.530 |                 0.537 |  0.550 |  0.540 |
| nemotron-3.5-lightning-30b | nimble-9b                  |             0.613 |                    0.598 |       0.555 |                 0.580 |  0.583 |  0.570 |
| nemotron-3.5-lightning-30b | pplx-decider-flash-4b      |             0.605 |                    0.522 |       0.570 |                 0.560 |  0.573 |  0.552 |
| nemotron-3.5-lightning-30b | strands-decider-2b         |             0.495 |                    0.480 |       0.477 |                 0.448 |  0.487 |  0.512 |
| nemotron-3.5-lightning-30b | tev1-4b                    |             0.613 |                    0.540 |       0.583 |                 0.595 |  0.573 |  0.590 |
| nimble-9b                  | kev-9b                     |             0.715 |                    0.623 |       0.723 |                 0.647 |  0.735 |  0.733 |
| pplx-decider-flash-4b      | kev-9b                     |             0.632 |                    0.520 |       0.652 |                 0.605 |  0.665 |  0.708 |
| pplx-decider-flash-4b      | laya-421m                  |             0.275 |                    0.195 |       0.273 |                 0.242 |  0.270 |  0.242 |
| pplx-decider-flash-4b      | nimble-9b                  |             0.738 |                    0.682 |       0.772 |                 0.730 |  0.755 |  0.748 |
| qwen3.8-27b                | autotrust-jev-9b           |             0.688 |                    0.603 |       0.684 |                 0.680 |  0.675 |  0.690 |
| qwen3.8-27b                | clef-27b                   |             0.672 |                    0.667 |       0.682 |                 0.713 |  0.670 |  0.718 |
| qwen3.8-27b                | d3-9b                      |             0.635 |                    0.537 |       0.602 |                 0.600 |  0.645 |  0.655 |
| qwen3.8-27b                | gemma4-26b                 |             0.637 |                    0.600 |       0.554 |                 0.383 |  0.541 |  0.453 |
| qwen3.8-27b                | glm-4.7-flash              |             0.615 |                    0.675 |       0.589 |                 0.575 |  0.610 |  0.610 |
| qwen3.8-27b                | granite4.2-30b             |             0.598 |                    0.593 |       0.581 |                 0.593 |  0.599 |  0.603 |
| qwen3.8-27b                | kev-9b                     |             0.603 |                    0.468 |       0.556 |                 0.595 |  0.585 |  0.608 |
| qwen3.8-27b                | laya-421m                  |             0.263 |                    0.287 |       0.286 |                 0.300 |  0.312 |  0.292 |
| qwen3.8-27b                | magistral-24b              |             0.627 |                    0.507 |       0.628 |                 0.631 |  0.613 |  0.625 |
| qwen3.8-27b                | muse-glimmer-30b           |             0.588 |                    0.627 |       0.602 |                 0.605 |  0.590 |  0.635 |
| qwen3.8-27b                | nemotron-3.5-lightning-30b |             0.627 |                    0.598 |       0.579 |                 0.613 |  0.640 |  0.605 |
| qwen3.8-27b                | nimble-9b                  |             0.685 |                    0.690 |       0.672 |                 0.685 |  0.688 |  0.688 |
| qwen3.8-27b                | pplx-decider-flash-4b      |             0.690 |                    0.580 |       0.662 |                 0.647 |  0.647 |  0.635 |
| qwen3.8-27b                | strands-decider-2b         |             0.480 |                    0.343 |       0.494 |                 0.463 |  0.522 |  0.562 |
| qwen3.8-27b                | tev1-4b                    |             0.642 |                    0.575 |       0.664 |                 0.630 |  0.615 |  0.635 |
| strands-decider-2b         | clef-27b                   |             0.512 |                    0.417 |       0.547 |                 0.510 |  0.583 |  0.598 |
| strands-decider-2b         | d3-9b                      |             0.552 |                    0.430 |       0.522 |                 0.497 |  0.565 |  0.557 |
| strands-decider-2b         | kev-9b                     |             0.570 |                    0.487 |       0.532 |                 0.525 |  0.585 |  0.570 |
| strands-decider-2b         | laya-421m                  |             0.427 |                    0.465 |       0.407 |                 0.470 |  0.400 |  0.383 |
| strands-decider-2b         | nimble-9b                  |             0.580 |                    0.415 |       0.550 |                 0.485 |  0.595 |  0.593 |
| strands-decider-2b         | pplx-decider-flash-4b      |             0.522 |                    0.378 |       0.530 |                 0.435 |  0.532 |  0.527 |
| tev1-4b                    | clef-27b                   |             0.580 |                    0.590 |       0.642 |                 0.595 |  0.600 |  0.637 |
| tev1-4b                    | d3-9b                      |             0.598 |                    0.618 |       0.625 |                 0.613 |  0.640 |  0.645 |
| tev1-4b                    | kev-9b                     |             0.595 |                    0.535 |       0.630 |                 0.578 |  0.660 |  0.640 |
| tev1-4b                    | laya-421m                  |             0.325 |                    0.225 |       0.287 |                 0.297 |  0.302 |  0.278 |
| tev1-4b                    | nimble-9b                  |             0.698 |                    0.650 |       0.720 |                 0.650 |  0.698 |  0.703 |
| tev1-4b                    | pplx-decider-flash-4b      |             0.652 |                    0.630 |       0.682 |                 0.637 |  0.655 |  0.685 |
| tev1-4b                    | strands-decider-2b         |             0.547 |                    0.375 |       0.535 |                 0.470 |  0.565 |  0.565 |

## Diagnostics
### Least stable questions
| qid   |   CR_mean |   strict_rate |   entropy |
|:------|----------:|--------------:|----------:|
| Q011  |     0.686 |         0.225 |     0.409 |
| Q045  |     0.708 |         0.225 |     0.381 |
| Q097  |     0.713 |         0.196 |     0.388 |
| Q032  |     0.725 |         0.314 |     0.381 |
| Q009  |     0.725 |         0.196 |     0.381 |
| Q081  |     0.728 |         0.137 |     0.752 |
| Q040  |     0.748 |         0.294 |     0.347 |
| Q036  |     0.755 |         0.333 |     0.260 |
| Q015  |     0.762 |         0.333 |     0.327 |
| Q091  |     0.762 |         0.363 |     0.332 |

### Paraphrases that flip most often vs. their original
High flip rates across all models may mean the paraphrase changed the meaning.

| qid   | variant   |   flip_rate |   n |
|:------|:----------|------------:|----:|
| Q081  | p1        |       0.804 | 102 |
| Q009  | p3        |       0.745 | 102 |
| Q011  | p3        |       0.627 | 102 |
| Q040  | p3        |       0.598 | 102 |
| Q045  | p2        |       0.598 | 102 |
| Q097  | p2        |       0.588 | 102 |
| Q097  | p3        |       0.549 | 102 |
| Q040  | p1        |       0.520 | 102 |
| Q085  | p1        |       0.520 | 102 |
| Q040  | p2        |       0.500 | 102 |

### Parse methods
| method    |     n |
|:----------|------:|
| exact     | 38161 |
| index     |  2028 |
| refusal   |   266 |
| no_match  |   177 |
| fuzzy     |    64 |
| ambiguous |    50 |
| contains  |    48 |
