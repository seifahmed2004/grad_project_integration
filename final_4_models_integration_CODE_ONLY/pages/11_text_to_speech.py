import streamlit as st

from final_4_models_integration_CODE_ONLY.app.model_utils import read_binary_result
from final_4_models_integration_CODE_ONLY.app.ui import (
    page_header,
    render_adapter_help,
    require_complete_profile,
    status_badge,
)
from final_4_models_integration_CODE_ONLY.model_adapters.text_to_speech import synthesize_speech


page_header(
    eyebrow="MODEL 2",
    title="Text to Speech",
    description="Enter text and generate natural speech audio.",
    icon="🔊",
)

status_badge("Model page ready", True)
st.caption(
    "Expected checkpoints: models/best_tts_acoustic.pth and models/vocoder_best.pt"
)

if require_complete_profile():
    text = st.text_area(
        "Text to synthesize",
        height=180,
        max_chars=1000,
        placeholder="Type the sentence you want Ishara to speak...",
    )
    st.caption(f"{len(text)}/1000 characters")

    if st.button(
        "Generate speech",
        type="primary",
        use_container_width=True,
        disabled=not text.strip(),
    ):
        try:
            with st.spinner("Generating speech..."):
                output = synthesize_speech(text.strip())
                audio_bytes = read_binary_result(output)

            st.success("Speech generated successfully.")
            st.audio(audio_bytes, format="audio/wav")
            st.download_button(
                "Download WAV",
                data=audio_bytes,
                file_name="ishara_speech.wav",
                mime="audio/wav",
                use_container_width=True,
            )
        except NotImplementedError as error:
            st.error(str(error))
        except Exception as error:
            st.exception(error)

render_adapter_help(
    "model_adapters/text_to_speech.py",
    "synthesize_speech(text)",
)
