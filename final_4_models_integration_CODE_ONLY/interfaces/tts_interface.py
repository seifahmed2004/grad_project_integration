import os
import json
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, Any

import soundfile as sf


def clean_text(text: str) -> str:
    text = str(text or "").strip()
    return " ".join(text.split())


class TTSInterface:
    """
    Kokoro TTS wrapper.

    This replaces the old Acoustic + HiFi-GAN TTS pipeline.
    The backend can still call:

        get_tts_model().synthesize(text, output_path)

    without changing the frontend.
    """

    def __init__(self, device: str = "cpu"):
        self.device = device
        self.engine_name = "kokoro"

    def synthesize(self, text: str, output_path: str) -> Dict[str, Any]:
        text = clean_text(text)

        if not text:
            raise ValueError("Input text is empty.")

        output_path = str(output_path)

        out_dir = os.path.dirname(output_path)
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)

        # Import here so the server can start even before Kokoro is loaded.
        from tts_inference import text_to_speech

        generated_path = text_to_speech(text, output_path)

        # Read audio metadata
        duration_sec = None
        sample_rate = 24000

        try:
            info = sf.info(generated_path)
            sample_rate = int(info.samplerate)
            duration_sec = round(float(info.frames) / float(info.samplerate), 3)
        except Exception:
            pass

        metadata = {
            "input_text": text,
            "clean_text": text,
            "output_path": str(generated_path),
            "sample_rate": sample_rate,
            "duration_sec": duration_sec,
            "tts_engine": self.engine_name,
            "vocoder": "kokoro",
            "created_at": datetime.now().isoformat(timespec="seconds"),
        }

        metadata_path = str(Path(generated_path).with_suffix(".json"))

        with open(metadata_path, "w", encoding="utf-8") as f:
            json.dump(metadata, f, ensure_ascii=False, indent=2)

        metadata["metadata_path"] = metadata_path

        return metadata


def load_tts_interface(
    acoustic_checkpoint_path: Optional[str] = None,
    vocoder_checkpoint_path: Optional[str] = None,
    device: str = "cpu",
    **kwargs
) -> TTSInterface:
    """
    Keeps the same function name/signature used by backend/app.py.
    acoustic_checkpoint_path and vocoder_checkpoint_path are ignored now,
    because Kokoro replaces the old custom TTS model.
    """
    return TTSInterface(device=device)