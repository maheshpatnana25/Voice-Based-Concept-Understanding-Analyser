"""
Voice-Based Concept Understanding Analyser (VBCUA)
Main Streamlit application entry point.

Run with:
    streamlit run app.py
"""

import streamlit as st

from modules import speech_to_text
from modules import semantic_analysis
from modules import audio_features
from modules import scoring
from modules import feedback_generator
from modules import report_generator
from ui import dashboard


def main():
    st.set_page_config(page_title="VBCUA", page_icon="🎙️", layout="wide")
    st.title("🎙️ Voice-Based Concept Understanding Analyser")

    # TODO: wire up the full pipeline here:
    # 1. Accept audio upload from user
    # 2. transcript = speech_to_text.transcribe(audio_file)
    # 3. similarity = semantic_analysis.compare(transcript, reference_text)
    # 4. fluency_metrics = audio_features.analyse(audio_file)
    # 5. final_score = scoring.calculate_score(similarity, fluency_metrics)
    # 6. feedback = feedback_generator.generate(final_score, similarity, fluency_metrics)
    # 7. report_generator.create_pdf(transcript, similarity, fluency_metrics, feedback)
    # 8. dashboard.render(transcript, similarity, fluency_metrics, feedback)

    dashboard.render_placeholder()


if __name__ == "__main__":
    main()
