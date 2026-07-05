"""
audio_features.py
-------------------
Extracts fluency-related audio features (filler words, pause ratio,
RMS energy, waveform data) using Librosa.
"""

import librosa
import numpy as np

FILLER_WORDS = ["um", "uh", "like", "you know", "so", "actually"]


def load_audio(audio_path: str):
    y, sr = librosa.load(audio_path, sr=None)
    return y, sr


def compute_rms_energy(y: np.ndarray) -> float:
    rms = librosa.feature.rms(y=y)
    return float(np.mean(rms))


def compute_pause_ratio(y: np.ndarray, sr: int, top_db: int = 25) -> float:
    """Estimate the proportion of the clip that is silence/pauses."""
    intervals = librosa.effects.split(y, top_db=top_db)
    voiced_duration = sum((end - start) for start, end in intervals) / sr
    total_duration = len(y) / sr
    if total_duration == 0:
        return 0.0
    pause_ratio = 1 - (voiced_duration / total_duration)
    return round(max(0.0, pause_ratio), 4)


def count_filler_words(transcript: str) -> dict:
    """Count occurrences of common filler words in the transcript."""
    text = transcript.lower()
    counts = {word: text.count(word) for word in FILLER_WORDS}
    counts["total"] = sum(counts.values())
    return counts


def get_waveform_data(audio_path: str):
    """Return waveform samples and sample rate for visualization."""
    y, sr = load_audio(audio_path)
    return y, sr
