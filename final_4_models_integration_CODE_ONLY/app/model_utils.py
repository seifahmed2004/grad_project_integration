from __future__ import annotations

import tempfile
from pathlib import Path
from typing import BinaryIO


def save_uploaded_file(uploaded_file, suffix: str | None = None) -> Path:
    """Save a Streamlit UploadedFile to a temporary local path."""
    file_suffix = suffix or Path(uploaded_file.name).suffix
    with tempfile.NamedTemporaryFile(delete=False, suffix=file_suffix) as temporary:
        temporary.write(uploaded_file.getbuffer())
        return Path(temporary.name)


def read_binary_result(result) -> bytes:
    """Normalize bytes or a path returned by a model adapter."""
    if isinstance(result, bytes):
        return result

    path = Path(result)
    if not path.exists():
        raise FileNotFoundError(f"Model output was not found: {path}")
    return path.read_bytes()
