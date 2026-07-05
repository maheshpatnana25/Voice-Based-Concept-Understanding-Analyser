"""Unit tests for modules/semantic_analysis.py"""

from modules import semantic_analysis


def test_identical_text_high_similarity():
    text = "Machine learning is a subset of artificial intelligence."
    score = semantic_analysis.compute_similarity(text, text)
    assert score > 0.9


def test_classify_understanding_labels():
    assert semantic_analysis.classify_understanding(0.9) == "Strong Understanding"
    assert semantic_analysis.classify_understanding(0.6) == "Moderate Understanding"
    assert semantic_analysis.classify_understanding(0.2) == "Poor Understanding"
