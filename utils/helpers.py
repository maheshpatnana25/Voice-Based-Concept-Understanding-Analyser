"""
helpers.py
-----------
General-purpose utility/helper functions used across the application.
"""

import os


def ensure_dir(path: str):
    """Create a directory if it doesn't already exist."""
    os.makedirs(path, exist_ok=True)
    return path


def get_file_extension(filename: str) -> str:
    return os.path.splitext(filename)[1].lower()


def is_supported_audio(filename: str) -> bool:
    supported = {".wav", ".mp3", ".m4a", ".flac"}
    return get_file_extension(filename) in supported
