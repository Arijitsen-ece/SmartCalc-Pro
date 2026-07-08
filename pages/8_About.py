"""
8_About.py
===========
Streamlit page: About — developer info, project information, version,
libraries used, and a GitHub link.
"""

from __future__ import annotations

import streamlit as st

from utils.constants import (
    APP_AUTHOR,
    APP_GITHUB_URL,
    APP_NAME,
    APP_TAGLINE,
    APP_VERSION,
    LIBRARIES_USED,
)
from utils.helpers import inject_custom_css, render_page_header, safe_display_logo

st.set_page_config(page_title="About | SmartCalc Pro", page_icon="ℹ️", layout="wide")
inject_custom_css()
render_page_header("About SmartCalc Pro", "Project information, credits, and version details.", icon="ℹ️")

col_logo, col_info = st.columns([1, 3], gap="large")

with col_logo:
    safe_display_logo(width=120)

with col_info:
    st.markdown(f"### {APP_NAME}")
    st.markdown(f"*{APP_TAGLINE}*")
    st.markdown(
        f"""
        - **Version:** {APP_VERSION}
        - **Developer:** {APP_AUTHOR}
        - **Repository:** [{APP_GITHUB_URL}]({APP_GITHUB_URL})
        """
    )
    st.link_button("⭐ View on GitHub", APP_GITHUB_URL, use_container_width=False)

st.divider()

st.subheader("📦 Libraries Used")
library_cols = st.columns(len(LIBRARIES_USED))
for column, library in zip(library_cols, LIBRARIES_USED):
    with column:
        st.markdown(
            f"""
            <div class="smartcalc-card" style="text-align: center;">
                <strong>{library}</strong>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.divider()

st.subheader("🧭 Project Overview")
st.markdown(
    """
    **SmartCalc Pro** is a modular, multi-page calculator suite built entirely
    in Streamlit. It brings together everyday arithmetic, scientific
    functions, function plotting, matrix algebra, descriptive statistics,
    unit conversion, and a persistent calculation history — all inside a
    single, cleanly-architected application.

    The codebase separates concerns into three layers:

    - **`utils/`** — constants, validators, formatters, and shared UI helpers.
    - **`calculator/`** — pure, UI-independent computational logic per module.
    - **`pages/`** — Streamlit pages that wire the UI to the calculator layer.

    This separation keeps every module independently testable and easy to
    extend without touching unrelated code.
    """
)

st.subheader("📬 Feedback & Contributions")
st.markdown(
    "Found a bug or have a feature idea? Open an issue or pull request on "
    f"the [GitHub repository]({APP_GITHUB_URL})."
)
