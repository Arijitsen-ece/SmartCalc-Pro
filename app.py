"""
app.py
======
SmartCalc Pro — main entry point.

Renders the Home page: welcome banner, sidebar branding, quick feature
cards, and navigation guidance. Streamlit's multipage-app mechanism
automatically picks up every file inside `pages/` and lists them in the
sidebar.
"""

from __future__ import annotations

import streamlit as st

from utils.constants import APP_ICON, APP_NAME, APP_TAGLINE, APP_VERSION
from utils.helpers import (
    inject_custom_css,
    render_feature_card,
    render_page_header,
    safe_display_logo,
)

st.set_page_config(
    page_title=f"{APP_NAME} | Home",
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_custom_css()

# --------------------------------------------------------------------------- #
# SIDEBAR — Branding
# --------------------------------------------------------------------------- #
with st.sidebar:
    safe_display_logo(width=80)
    st.markdown(f"### {APP_NAME}")
    st.markdown(f"<span class='smartcalc-muted'>v{APP_VERSION}</span>", unsafe_allow_html=True)
    st.divider()
    st.markdown(
        "Use the navigation above to jump into any calculator module — "
        "your work is saved automatically to **History**."
    )

# --------------------------------------------------------------------------- #
# MAIN — Welcome Banner
# --------------------------------------------------------------------------- #
render_page_header(f"Welcome to {APP_NAME}", APP_TAGLINE, icon=APP_ICON)

st.markdown(
    """
    <div class="smartcalc-card">
        <h4 style="margin-top:0;">🚀 One suite, every calculation you need</h4>
        <p class="smartcalc-muted" style="margin-bottom:0;">
        SmartCalc Pro brings arithmetic, scientific functions, graph plotting,
        matrix algebra, statistics, and unit conversion together in a single,
        fast, and elegant dashboard — with every calculation automatically
        saved to your history.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.subheader("Quick Access")

feature_cards = [
    ("➕", "Basic Calculator", "Addition, subtraction, multiplication, division, modulus, power."),
    ("🔬", "Scientific", "Roots, logs, exponentials, trigonometry, and constants."),
    ("📈", "Graph Plotter", "Plot any function of x with interactive zoom and pan."),
    ("🧩", "Matrix", "Add, subtract, multiply, transpose, invert, and more."),
    ("📊", "Statistics", "Mean, median, mode, variance, std dev, and quartiles."),
    ("🔁", "Unit Converter", "Length, weight, temperature, area, volume, time, speed."),
    ("🕘", "History", "Review, filter, export, or clear past calculations."),
    ("ℹ️", "About", "Project details, version, and libraries used."),
]

card_columns = st.columns(4, gap="medium")
for index, (icon, title, description) in enumerate(feature_cards):
    with card_columns[index % 4]:
        render_feature_card(icon, title, description)

st.divider()
st.markdown(
    "<p class='smartcalc-muted' style='text-align:center;'>"
    f"{APP_NAME} · v{APP_VERSION} · Built with Streamlit"
    "</p>",
    unsafe_allow_html=True,
)
