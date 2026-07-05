"""
scoring.py
-----------
Combines semantic similarity and fluency metrics into a single
Conceptual Understanding Score.
"""


def calculate_score(similarity: float, fluency_metrics: dict,
                     weight_similarity: float = 0.7,
                     weight_fluency: float = 0.3) -> float:
    """
    Calculate a final composite score (0-100).

    Args:
        similarity: Semantic similarity score (0-1).
        fluency_metrics: Dict containing 'pause_ratio' and 'filler_count'.
        weight_similarity: Weight given to conceptual accuracy.
        weight_fluency: Weight given to speech fluency.

    Returns:
        Final score out of 100.
    """
    pause_ratio = fluency_metrics.get("pause_ratio", 0)
    filler_count = fluency_metrics.get("filler_count", 0)

    fluency_score = max(0.0, 1 - (pause_ratio * 0.5) - (filler_count * 0.02))
    fluency_score = min(fluency_score, 1.0)

    final_score = (similarity * weight_similarity + fluency_score * weight_fluency) * 100
    return round(final_score, 2)
