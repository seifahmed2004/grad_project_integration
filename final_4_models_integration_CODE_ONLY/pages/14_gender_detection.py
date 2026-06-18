import streamlit as st

from final_4_models_integration_CODE_ONLY.app.model_utils import save_uploaded_file
from final_4_models_integration_CODE_ONLY.app.ui import (
    page_header,
    render_adapter_help,
    require_complete_profile,
    status_badge,
)
from final_4_models_integration_CODE_ONLY.model_adapters.gender_detection import predict_gender


page_header(
    eyebrow="MODEL 5",
    title="Gender Detection",
    description="Upload a face image and predict the model's gender class.",
    icon="👤",
)

status_badge("Model page ready", True)
st.caption(
    "Expected checkpoints: models/best_gender_utkface.pth "
    "and models/yolov8n-face-lindevs.pt"
)

if require_complete_profile():
    uploaded_image = st.file_uploader(
        "Upload a face image",
        type=["jpg", "jpeg", "png", "webp"],
        key="gender_image",
    )

    if uploaded_image:
        st.image(uploaded_image, caption="Uploaded image", width=420)

        if st.button(
            "Detect gender class",
            type="primary",
            use_container_width=True,
        ):
            image_path = save_uploaded_file(uploaded_image)
            try:
                with st.spinner("Detecting the face and running the model..."):
                    result = predict_gender(image_path)

                st.success("Gender detection completed.")
                result_columns = st.columns(2)
                result_columns[0].metric(
                    "Predicted class",
                    result.get("gender", "—"),
                )
                confidence = result.get("confidence")
                result_columns[1].metric(
                    "Confidence",
                    f"{float(confidence) * 100:.1f}%"
                    if confidence is not None
                    else "—",
                )

                probabilities = result.get("probabilities", {})
                if probabilities:
                    st.subheader("Class probabilities")
                    st.bar_chart(probabilities)

                st.info(
                    "This is the model's dataset class prediction. It does not "
                    "automatically overwrite the gender saved in your profile."
                )
            except NotImplementedError as error:
                st.error(str(error))
            except Exception as error:
                st.exception(error)

render_adapter_help(
    "model_adapters/gender_detection.py",
    "predict_gender(image_path)",
)
