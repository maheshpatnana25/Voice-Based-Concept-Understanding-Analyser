"""
dashboard.py
-------------
Streamlit UI components for displaying evaluation results.
"""

import streamlit as st


def render_placeholder():
    st.info("Upload an audio explanation to begin evaluation. (UI to be implemented)")


def render(transcript: str, similarity_label: str, score: float,
           fluency_metrics: dict, feedback: str):
    st.subheader("📝 Transcript")
    st.write(transcript)

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Conceptual Understanding", similarity_label)
    with col2:
        st.metric("Final Score", f"{score}/100")

    st.subheader("🗣️ Fluency Metrics")
    st.json(fluency_metrics)

    st.subheader("💬 Feedback")
    st.write(feedback)
