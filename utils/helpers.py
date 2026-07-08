"""
helpers.py
==========
Shared UI helper functions: custom CSS injection, page-header rendering,
image loading, and small reusable Streamlit components used across pages.
"""

from __future__ import annotations

import base64
from pathlib import Path
from typing import Optional

import streamlit as st

from utils.constants import (
    ASSETS_DIR,
    COLOR_BACKGROUND,
    COLOR_CARD_BG,
    COLOR_ERROR,
    COLOR_MUTED,
    COLOR_PRIMARY,
    COLOR_PRIMARY_DARK,
    COLOR_SECONDARY,
    COLOR_SUCCESS,
    COLOR_TEXT,
)


def inject_custom_css() -> None:
    """Inject the app-wide custom CSS theme into the current Streamlit page.

    This should be called once near the top of every page (including
    ``app.py``) so styling stays perfectly consistent across the app.
    """
    st.markdown(
        f"""
        <style>
        /* ---------- Global ---------- */
        .stApp {{
            background-color: {COLOR_BACKGROUND};
            color: {COLOR_TEXT};
        }}

        /* ---------- Sidebar ---------- */
        section[data-testid="stSidebar"] {{
            background-color: {COLOR_CARD_BG};
            border-right: 1px solid rgba(255, 255, 255, 0.05);
        }}

        /* ---------- Headings ---------- */
        h1, h2, h3, h4 {{
            color: {COLOR_TEXT};
            font-weight: 700;
        }}

        /* ---------- Buttons ---------- */
        .stButton > button {{
            background: linear-gradient(135deg, {COLOR_PRIMARY} 0%, {COLOR_PRIMARY_DARK} 100%);
            color: white;
            border: none;
            border-radius: 10px;
            padding: 0.6rem 1.4rem;
            font-weight: 600;
            transition: transform 0.15s ease, box-shadow 0.15s ease;
        }}
        .stButton > button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 16px rgba(108, 92, 231, 0.45);
        }}

        /* ---------- Metric Cards ---------- */
        [data-testid="stMetric"] {{
            background-color: {COLOR_CARD_BG};
            border: 1px solid rgba(255, 255, 255, 0.06);
            border-radius: 14px;
            padding: 1rem;
        }}

        /* ---------- Cards (custom container) ---------- */
        .smartcalc-card {{
            background-color: {COLOR_CARD_BG};
            border-radius: 16px;
            padding: 1.4rem 1.6rem;
            border: 1px solid rgba(255, 255, 255, 0.06);
            margin-bottom: 1rem;
            transition: transform 0.15s ease, box-shadow 0.15s ease;
        }}
        .smartcalc-card:hover {{
            transform: translateY(-3px);
            box-shadow: 0 10px 24px rgba(0, 0, 0, 0.35);
        }}

        .smartcalc-badge {{
            display: inline-block;
            background: {COLOR_SECONDARY};
            color: #05221f;
            border-radius: 999px;
            padding: 0.15rem 0.7rem;
            font-size: 0.75rem;
            font-weight: 700;
        }}

        .smartcalc-muted {{
            color: {COLOR_MUTED};
            font-size: 0.9rem;
        }}

        .smartcalc-success {{
            color: {COLOR_SUCCESS};
            font-weight: 600;
        }}

        .smartcalc-error {{
            color: {COLOR_ERROR};
            font-weight: 600;
        }}

        /* ---------- Result box ---------- */
        .smartcalc-result {{
            background: linear-gradient(135deg, rgba(108,92,231,0.15) 0%, rgba(0,206,201,0.10) 100%);
            border-left: 4px solid {COLOR_PRIMARY};
            border-radius: 10px;
            padding: 1rem 1.2rem;
            font-size: 1.3rem;
            font-weight: 700;
            margin-top: 0.5rem;
        }}

        /* ---------- Tabs ---------- */
        .stTabs [data-baseweb="tab"] {{
            font-weight: 600;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_page_header(title: str, subtitle: str = "", icon: str = "") -> None:
    """Render a consistent page header used at the top of every page.

    Args:
        title: Main page title.
        subtitle: Optional subtitle/description shown below the title.
        icon: Optional emoji/icon prefix.
    """
    st.markdown(
        f"""
        <div style="padding-bottom: 0.5rem;">
            <h1 style="margin-bottom: 0;">{icon} {title}</h1>
            <p class="smartcalc-muted">{subtitle}</p>
        </div>
        <hr style="border-color: rgba(255,255,255,0.08); margin-top: 0;">
        """,
        unsafe_allow_html=True,
    )


def render_feature_card(icon: str, title: str, description: str) -> None:
    """Render a single feature/quick-access card (used on the Home page).

    Args:
        icon: Emoji icon representing the feature.
        title: Card title.
        description: Short description text.
    """
    st.markdown(
        f"""
        <div class="smartcalc-card">
            <div style="font-size: 1.8rem;">{icon}</div>
            <h4 style="margin: 0.3rem 0 0.2rem 0;">{title}</h4>
            <p class="smartcalc-muted" style="margin: 0;">{description}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_result_box(label: str, value: str) -> None:
    """Render a highlighted result box for calculation outputs.

    Args:
        label: Short label describing the result (e.g. "Result").
        value: The formatted result string to display.
    """
    st.markdown(
        f"""
        <div class="smartcalc-result">
            {label}: {value}
        </div>
        """,
        unsafe_allow_html=True,
    )


def image_to_base64(image_path: Path) -> Optional[str]:
    """Safely convert an image file to a base64 string for embedding in HTML.

    Args:
        image_path: Path to the image file.

    Returns:
        Base64-encoded string, or None if the file does not exist.
    """
    if not image_path.exists():
        return None
    with open(image_path, "rb") as file:
        return base64.b64encode(file.read()).decode("utf-8")


def safe_display_logo(width: int = 90) -> None:
    """Display the app logo in the sidebar if it exists, else show the emoji icon.

    Args:
        width: Display width in pixels.
    """
    logo_path = ASSETS_DIR / "logo.png"
    if logo_path.exists():
        st.image(str(logo_path), width=width)
    else:
        st.markdown("### 🧮")
