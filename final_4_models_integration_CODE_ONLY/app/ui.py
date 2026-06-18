from __future__ import annotations

from pathlib import Path
from typing import Any

import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parents[1]
STYLE_PATH = PROJECT_ROOT / "assets" / "styles.css"


def load_global_css() -> None:
    if STYLE_PATH.exists():
        st.markdown(
            f"<style>{STYLE_PATH.read_text(encoding='utf-8')}</style>",
            unsafe_allow_html=True,
        )


def render_sidebar_user_card(user: dict[str, Any]) -> None:
    display_name = user.get("full_name") or "Ishara User"
    first_letter = display_name[:1].upper()
    age = user.get("age")
    gender = user.get("gender")

    profile_line = "Profile incomplete"
    if age is not None and gender:
        profile_line = f"{age} years · {gender}"

    st.sidebar.markdown(
        f"""
        <div class="sidebar-user-card">
            <div class="avatar-circle">{first_letter}</div>
            <div class="sidebar-user-details">
                <strong>{display_name}</strong>
                <span>{profile_line}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def page_header(
    *,
    eyebrow: str,
    title: str,
    description: str,
    icon: str,
) -> None:
    st.markdown(
        f"""
        <section class="page-heading">
            <div class="page-heading-icon">{icon}</div>
            <div>
                <span class="eyebrow">{eyebrow}</span>
                <h1>{title}</h1>
                <p>{description}</p>
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def status_badge(label: str, ready: bool) -> None:
    css_class = "status-ready" if ready else "status-pending"
    icon = "●"
    st.markdown(
        f'<span class="status-badge {css_class}">{icon} {label}</span>',
        unsafe_allow_html=True,
    )


def model_card(
    *,
    icon: str,
    title: str,
    description: str,
    input_label: str,
    output_label: str,
) -> None:
    st.markdown(
        f"""
        <article class="model-card">
            <div class="model-card-icon">{icon}</div>
            <h3>{title}</h3>
            <p>{description}</p>
            <div class="model-meta">
                <span><b>Input</b>{input_label}</span>
                <span><b>Output</b>{output_label}</span>
            </div>
        </article>
        """,
        unsafe_allow_html=True,
    )


def require_complete_profile() -> bool:
    user = st.session_state.get("user", {})
    complete = user.get("age") is not None and bool(user.get("gender"))
    if not complete:
        st.warning(
            "Complete your age and gender in **My Profile** before using the AI models."
        )
    return complete


def render_adapter_help(adapter_file: str, function_name: str) -> None:
    with st.expander("Model connection instructions"):
        st.markdown(
            f"""
            The website page is ready, but the existing model inference function
            must be connected in:

            `{adapter_file}`

            Replace the placeholder implementation of:

            `{function_name}`

            Keep the page and authentication code unchanged. This separation prevents
            model-loading logic from being mixed with the user interface.
            """
        )
