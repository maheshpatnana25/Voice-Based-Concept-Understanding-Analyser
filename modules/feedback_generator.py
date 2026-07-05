"""
feedback_generator.py
-----------------------
Generates structured, human-readable feedback based on scoring results.
"""


def generate_feedback(score: float, similarity_label: str, fluency_metrics: dict) -> str:
    """Generate qualitative feedback text for the user."""
    lines = [f"Overall Score: {score}/100", f"Conceptual Understanding: {similarity_label}"]

    filler_total = fluency_metrics.get("filler_count", 0)
    pause_ratio = fluency_metrics.get("pause_ratio", 0)

    if filler_total > 5:
        lines.append("Try to reduce filler words such as 'um' and 'like' for clearer delivery.")
    else:
        lines.append("Good control over filler words.")

    if pause_ratio > 0.4:
        lines.append("Frequent pauses detected; practice speaking more continuously.")
    else:
        lines.append("Pacing and pause control look good.")

    return "\n".join(lines)
