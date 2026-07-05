"""Unit tests for modules/scoring.py"""

from modules import scoring


def test_calculate_score_perfect_case():
    fluency_metrics = {"pause_ratio": 0.0, "filler_count": 0}
    score = scoring.calculate_score(similarity=1.0, fluency_metrics=fluency_metrics)
    assert score == 100.0


def test_calculate_score_penalizes_fillers():
    good = scoring.calculate_score(0.8, {"pause_ratio": 0.0, "filler_count": 0})
    bad = scoring.calculate_score(0.8, {"pause_ratio": 0.0, "filler_count": 10})
    assert bad < good
