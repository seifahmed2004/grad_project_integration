import tempfile
from pathlib import Path

import streamlit as st

from final_4_models_integration_CODE_ONLY.app.model_utils import save_uploaded_file
from final_4_models_integration_CODE_ONLY.app.ui import (
    page_header,
    render_adapter_help,
    require_complete_profile,
    status_badge,
)
from final_4_models_integration_CODE_ONLY.model_adapters.sign_language import predict_sign_language


page_header(
    eyebrow="MODEL 1",
    title="Sign Language to Text",
    description="Upload a sign-language video and translate it into text.",
    icon="🤟",
)

status_badge("Model page ready", True)
st.caption("Expected checkpoint: models/asl_landmark_best_v3.pth")

if require_complete_profile():
    uploaded_video = st.file_uploader(
        "Upload a sign-language video",
        type=["mp4", "mov", "avi", "mkv"],
        help="Use a clear video with the signer visible.",
    )

    if uploaded_video:
        st.video(uploaded_video)
        if st.button(
            "Translate signs",
            type="primary",
            use_container_width=True,
        ):
            video_path = save_uploaded_file(uploaded_video)
            try:
                with st.spinner("Analyzing the sign-language video..."):
                    result = predict_sign_language(video_path)

                st.success("Translation completed.")
                st.subheader("Predicted text")
                st.markdown(
                    f'<div class="result-box">{result.get("text", "")}</div>',
                    unsafe_allow_html=True,
                )

                confidence = result.get("confidence")
                if confidence is not None:
                    st.metric("Confidence", f"{float(confidence) * 100:.1f}%")

                top_predictions = result.get("top_predictions", [])
                if top_predictions:
                    st.subheader("Top predictions")
                    st.dataframe(
                        top_predictions,
                        use_container_width=True,
                        hide_index=True,
                    )
            except NotImplementedError as error:
                st.error(str(error))
            except Exception as error:
                st.exception(error)

render_adapter_help(
    "model_adapters/sign_language.py",
    "predict_sign_language(video_path)",
)
