from __future__ import annotations

from pathlib import Path


def synthesize_speech(text: str) -> bytes | Path:
    """
    Connect this function to the existing Text to Speech inference code.

    Return either:
      - WAV bytes, or
      - a pathlib.Path/string path to the generated WAV file.
    """
    # Example:
    # from backend.tts.inference import synthesize
    # return synthesize(text)
    raise NotImplementedError(
        "Connect your Text to Speech inference function in "
        "model_adapters/text_to_speech.py"
    )
