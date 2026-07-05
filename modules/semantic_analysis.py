"""
semantic_analysis.py
---------------------
Compares a user's transcribed explanation against a reference concept
using Sentence-BERT embeddings and cosine similarity.
"""

from sentence_transformers import SentenceTransformer, util

_model = None


def load_model():
    global _model
    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


def compute_similarity(user_text: str, reference_text: str) -> float:
    """
    Compute semantic similarity between user's explanation and the
    reference concept description.

    Returns:
        A similarity score between 0 and 1.
    """
    model = load_model()
    embeddings = model.encode([user_text, reference_text], convert_to_tensor=True)
    similarity = util.cos_sim(embeddings[0], embeddings[1]).item()
    return round(max(0.0, min(similarity, 1.0)), 4)


def classify_understanding(similarity: float) -> str:
    """Map a similarity score to a qualitative understanding label."""
    if similarity >= 0.75:
        return "Strong Understanding"
    elif similarity >= 0.5:
        return "Moderate Understanding"
    return "Poor Understanding"
