import streamlit as st

from final_4_models_integration_CODE_ONLY.app.model_utils import save_uploaded_file
from final_4_models_integration_CODE_ONLY.app.ui import (
    page_header,
    render_adapter_help,
    require_complete_profile,
    status_badge,
)
from final_4_models_integration_CODE_ONLY.model_adapters.speech_to_text import transcribe_audio


page_header(
    eyebrow="MODEL 3",
    title="Speech to Text",
    description="Upload an audio recording and convert the speech into text.",
    icon="🎙️",
)

status_badge("Model page ready", True)
st.caption("Expected checkpoint: models/best_speech_model.pth")

if require_complete_profile():
    uploaded_audio = st.file_uploader(
        "Upload an audio file",
        type=["wav", "mp3", "m4a", "flac", "ogg"],
    )

    if uploaded_audio:
        st.audio(uploaded_audio)
        if st.button(
            "Transcribe audio",
            type="primary",
            use_container_width=True,
        ):
            audio_path = save_uploaded_file(uploaded_audio)
            try:
                with st.spinner("Transcribing the audio..."):
                    result = transcribe_audio(audio_path)

                st.success("Transcription completed.")
                st.subheader("Recognized text")
                st.markdown(
                    f'<div class="result-box">{result.get("text", "")}</div>',
                    unsafe_allow_html=True,
                )

                confidence = result.get("confidence")
                if confidence is not None:
                    st.metric("Confidence", f"{float(confidence) * 100:.1f}%")
            except NotImplementedError as error:
                st.error(str(error))
            except Exception as error:
                st.exception(error)

render_adapter_help(
    "model_adapters/speech_to_text.py",
    "transcribe_audio(audio_path)",
)
