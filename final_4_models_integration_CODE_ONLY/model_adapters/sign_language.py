from __future__ import annotations

from pathlib import Path
from typing import Any


def predict_sign_language(video_path: Path) -> dict[str, Any]:
    """
    Connect this function to the existing Sign Language to Text inference code.

    Required return example:
        {
            "text": "hello",
            "confidence": 0.94,
            "top_predictions": [
                {"label": "hello", "confidence": 0.94},
                {"label": "thanks", "confidence": 0.04},
            ],
        }
    """
    # Example:
    # from backend.sign_language.inference import predict_video
    # return predict_video(str(video_path))
    raise NotImplementedError(
        "Connect your Sign Language to Text inference function in "
        "model_adapters/sign_language.py"
    )
