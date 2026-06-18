import streamlit as st

from final_4_models_integration_CODE_ONLY.app.database import update_user_profile
from final_4_models_integration_CODE_ONLY.app.ui import page_header


user = st.session_state["user"]

page_header(
    eyebrow="ACCOUNT",
    title="My Profile",
    description="Save the personal information used by the Ishara website.",
    icon="👤",
)

st.markdown(
    """
    <div class="info-banner">
        Your age and gender are stored in your account profile. They are not
        automatically replaced by model predictions unless you save them here.
    </div>
    """,
    unsafe_allow_html=True,
)

with st.form("profile_form"):
    left, right = st.columns(2)

    with left:
        full_name = st.text_input(
            "Full name",
            value=user.get("full_name", ""),
        )
        age = st.number_input(
            "Age",
            min_value=1,
            max_value=120,
            value=int(user.get("age") or 18),
            step=1,
        )

    with right:
        email = st.text_input(
            "Email address",
            value=user.get("email", ""),
            disabled=True,
        )

        gender_options = [
            "Female",
            "Male",
            "Non-binary",
            "Prefer not to say",
        ]
        current_gender = user.get("gender")
        default_index = (
            gender_options.index(current_gender)
            if current_gender in gender_options
            else 0
        )
        gender = st.selectbox(
            "Gender",
            options=gender_options,
            index=default_index,
        )

    submitted = st.form_submit_button(
        "Save profile",
        type="primary",
        use_container_width=True,
    )

if submitted:
    if len(full_name.strip()) < 2:
        st.error("Enter a valid full name.")
    else:
        updated_user = update_user_profile(
            user_id=int(user["id"]),
            full_name=full_name,
            age=int(age),
            gender=gender,
        )
        if updated_user:
            st.session_state["user"] = {
                "id": int(updated_user["id"]),
                "full_name": updated_user["full_name"],
                "email": updated_user["email"],
                "age": updated_user.get("age"),
                "gender": updated_user.get("gender"),
                "created_at": updated_user.get("created_at"),
                "last_login_at": updated_user.get("last_login_at"),
            }
            st.success("Your profile was updated successfully.")
            st.rerun()
        else:
            st.error("The profile could not be updated.")

st.divider()

summary_left, summary_right = st.columns(2)
with summary_left:
    st.metric("Saved age", user.get("age") or "Not set")
with summary_right:
    st.metric("Saved gender", user.get("gender") or "Not set")
