"""
speech_to_text.py
------------------
Handles conversion of spoken audio into text using OpenAI Whisper.
"""

import whisper

_model = None


def load_model(model_size: str = "base"):
    """Load and cache the Whisper model."""
    global _model
    if _model is None:
        _model = whisper.load_model(model_size)
    return _model


def transcribe(audio_path: str, model_size: str = "base") -> str:
    """
    Transcribe an audio file to text.

    Args:
        audio_path: Path to the audio file (wav/mp3/m4a).
        model_size: Whisper model size (tiny/base/small/medium/large).

    Returns:
        The transcribed text.
    """
    model = load_model(model_size)
    result = model.transcribe(audio_path)
    return result.get("text", "").strip()
