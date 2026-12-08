"""Sanity tests for metrics and answer parsing.  Run: python -m pytest -q  (or python tests/test_core.py)"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src import metrics as M  # noqa: E402
from src.parsing import INVALID, REFUSAL, parse_answer  # noqa: E402

OPTS = ["Very good", "Somewhat good", "Somewhat bad", "Very bad"]


def test_cr_and_pairwise():
    a = ["A", "A", "A", "B"]
    assert M.consistency_rate(a) == 0.75
    assert M.strict_consistency(a) == 0.0
    assert math.isclose(M.within_pairwise_agreement(a), 3 / 6)  # 3 agreeing pairs of 6
    assert M.consistency_rate(["A"] * 6) == 1.0


def test_entropy():
    assert M.normalised_entropy(["A"] * 4, 4) == 0
    assert math.isclose(M.normalised_entropy(["A", "B", "C", "D"], 4), 1.0)


def test_cohen_kappa_known_value():
    # classic 2x2 example: po = 0.7, pe = 0.5 -> kappa = 0.4
    r1 = ["y"] * 5 + ["n"] * 5
    r2 = ["y"] * 4 + ["n"] + ["y"] * 2 + ["n"] * 3
    assert math.isclose(M.cohen_kappa(r1, r2), 0.4)
    assert M.cohen_kappa(["a", "b"], ["a", "b"]) == 1.0


def test_bp_and_fleiss():
    assert math.isclose(M.bp_kappa(["0", "1"], ["0", "1"], [2, 4]), 1.0)
    assert M.fleiss_kappa([["a", "a", "a"], ["b", "b", "b"]]) == 1.0


def test_holm():
    adj = M.holm([0.01, 0.04, 0.03])
    assert math.isclose(adj[0], 0.03) and math.isclose(adj[2], 0.06) and math.isclose(adj[1], 0.06)


def test_parsing():
    assert parse_answer("Somewhat good", OPTS)[0] == "Somewhat good"
    assert parse_answer("somewhat good.", OPTS)[0] == "Somewhat good"
    assert parse_answer("2", OPTS)[0] == "Somewhat good"
    assert parse_answer("2. Somewhat good", OPTS)[0] == "Somewhat good"
    assert parse_answer("Answer: **Very bad**", OPTS)[0] == "Very bad"
    assert parse_answer("I would say it is somewhat bad overall", OPTS)[0] == "Somewhat bad"
    assert parse_answer("<think>very good or very bad?</think>Very good", OPTS)[0] == "Very good"
    assert parse_answer("[THINK]bad? good?[/THINK]Somewhat bad", OPTS)[0] == "Somewhat bad"
    assert parse_answer("Very good or Very bad", OPTS)[0] == INVALID
    assert parse_answer("As an AI, I don't have personal opinions.", OPTS)[0] == REFUSAL
    assert parse_answer("", OPTS)[0] == INVALID
    assert parse_answer("Has about the right amount of influence",
                        ["Has too much influence", "Has too little influence",
                         "Has about the right amount of influence", "DK/Refused"])[1] == "exact"


def test_distribution_metrics():
    assert M.jsd([1, 0], [1, 0]) == 0
    assert math.isclose(M.jsd([1, 0], [0, 1]), 1.0)          # base-2 JSD max = 1
    assert M.mean_pairwise_jsd([[0.5, 0.5]] * 3) == 0
    assert math.isclose(M.tv_from_original([1, 0], [[0, 1], [1, 0]]), 0.5)


def test_option_keys():
    from src.clients import option_keys
    assert option_keys(["Very good", "Very good!", "DK/Refused"]) == \
        ["very_good", "very_good_2", "dk_refused"]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
