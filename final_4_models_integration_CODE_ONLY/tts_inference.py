
import numpy as np
import soundfile as sf

_pipeline = None

def get_pipeline():
    global _pipeline
    if _pipeline is None:
        from kokoro import KPipeline
        _pipeline = KPipeline(lang_code="a")
    return _pipeline

def text_to_speech(text: str, output_path: str = "output.wav") -> str:
    pipeline = get_pipeline()
    chunks = []
    for _, _, audio in pipeline(text, voice="af_heart", speed=1.0):
        chunks.append(audio)
    audio = np.concatenate(chunks)
    sf.write(output_path, audio, 24000)
    return output_path
