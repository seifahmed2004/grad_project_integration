from __future__ import annotations

from pathlib import Path
from typing import Any


def transcribe_audio(audio_path: Path) -> dict[str, Any]:
    """
    Connect this function to the existing Speech to Text inference code.

    Required return example:
        {
            "text": "recognized sentence",
            "confidence": 0.90,
        }
    """
    # Example:
    # from backend.speech_to_text.inference import transcribe
    # return transcribe(str(audio_path))
    raise NotImplementedError(
        "Connect your Speech to Text inference function in "
        "model_adapters/speech_to_text.py"
    )
