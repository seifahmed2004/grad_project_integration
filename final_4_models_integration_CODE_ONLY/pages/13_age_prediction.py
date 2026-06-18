import streamlit as st

from final_4_models_integration_CODE_ONLY.app.model_utils import save_uploaded_file
from final_4_models_integration_CODE_ONLY.app.ui import (
    page_header,
    render_adapter_help,
    require_complete_profile,
    status_badge,
)
from final_4_models_integration_CODE_ONLY.model_adapters.age_prediction import predict_age


page_header(
    eyebrow="MODEL 4",
    title="Age Prediction",
    description="Upload a face image and estimate the person's age.",
    icon="🎂",
)

status_badge("Model page ready", True)
st.caption(
    "Expected checkpoints: models/best_age_efficientnet_b4_finetuned.pth "
    "and models/yolov8n-face-lindevs.pt"
)

if require_complete_profile():
    uploaded_image = st.file_uploader(
        "Upload a face image",
        type=["jpg", "jpeg", "png", "webp"],
        key="age_image",
    )

    if uploaded_image:
        st.image(uploaded_image, caption="Uploaded image", width=420)

        if st.button(
            "Predict age",
            type="primary",
            use_container_width=True,
        ):
            image_path = save_uploaded_file(uploaded_image)
            try:
                with st.spinner("Detecting the face and estimating age..."):
                    result = predict_age(image_path)

                st.success("Age prediction completed.")
                result_columns = st.columns(3)
                result_columns[0].metric(
                    "Estimated age",
                    result.get("age", "—"),
                )
                result_columns[1].metric(
                    "Age group",
                    result.get("age_group", "—"),
                )
                confidence = result.get("confidence")
                result_columns[2].metric(
                    "Confidence",
                    f"{float(confidence) * 100:.1f}%"
                    if confidence is not None
                    else "—",
                )

                st.info(
                    "This is a model estimate. It does not automatically overwrite "
                    "the age saved in your profile."
                )
            except NotImplementedError as error:
                st.error(str(error))
            except Exception as error:
                st.exception(error)

render_adapter_help(
    "model_adapters/age_prediction.py",
    "predict_age(image_path)",
)
