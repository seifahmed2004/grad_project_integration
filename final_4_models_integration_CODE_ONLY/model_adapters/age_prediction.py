from __future__ import annotations

from pathlib import Path
from typing import Any


def predict_age(image_path: Path) -> dict[str, Any]:
    """
    Connect this function to the existing Age Prediction inference code.

    Required return example:
        {
            "age": 24,
            "age_group": "21-30",
            "confidence": 0.86,
            "face_image": None,  # optional path or image object
        }
    """
    # Example:
    # from backend.age_prediction.inference import predict
    # return predict(str(image_path))
    raise NotImplementedError(
        "Connect your Age Prediction inference function in "
        "model_adapters/age_prediction.py"
    )
