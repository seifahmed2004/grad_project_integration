from __future__ import annotations

from pathlib import Path
from typing import Any


def predict_gender(image_path: Path) -> dict[str, Any]:
    """
    Connect this function to the existing Gender Detection inference code.

    Required return example:
        {
            "gender": "Female",
            "confidence": 0.93,
            "probabilities": {
                "Female": 0.93,
                "Male": 0.07,
            },
        }
    """
    # Example:
    # from backend.gender_detection.inference import predict
    # return predict(str(image_path))
    raise NotImplementedError(
        "Connect your Gender Detection inference function in "
        "model_adapters/gender_detection.py"
    )
