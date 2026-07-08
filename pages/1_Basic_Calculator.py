"""
1_Basic_Calculator.py
======================
Streamlit page: Basic Calculator (addition, subtraction, multiplication,
division, modulus, percentage, power).
"""

from __future__ import annotations

import streamlit as st

from calculator.arithmetic import calculate
from calculator.history import add_history_record
from utils.constants import BASIC_OPERATIONS
from utils.formatter import format_number
from utils.helpers import inject_custom_css, render_page_header, render_result_box
from utils.validators import validate_number

st.set_page_config(page_title="Basic Calculator | SmartCalc Pro", page_icon="➕", layout="wide")
inject_custom_css()
render_page_header(
    "Basic Calculator",
    "Perform everyday arithmetic — addition, subtraction, multiplication, "
    "division, modulus, percentage, and power.",
    icon="➕",
)

left_col, right_col = st.columns([1, 1], gap="large")

with left_col:
    st.subheader("Inputs")
    operation = st.selectbox("Select Operation", BASIC_OPERATIONS)
    value_a_raw = st.text_input("First Number (A)", value="0")
    value_b_raw = st.text_input("Second Number (B)", value="0")

    calculate_clicked = st.button("Calculate", use_container_width=True)

with right_col:
    st.subheader("Result")

    if calculate_clicked:
        try:
            value_a = validate_number(value_a_raw, "First number")
            value_b = validate_number(value_b_raw, "Second number")

            result = calculate(operation, value_a, value_b)
            formatted_result = format_number(result)

            render_result_box("Result", formatted_result)

            expression = f"{format_number(value_a)} {operation.split(' ')[0]} {format_number(value_b)}"
            add_history_record("Basic Calculator", expression, formatted_result)

        except ValueError as error:
            st.error(str(error))
    else:
        st.info("Enter values and click **Calculate** to see the result here.")

with st.expander("ℹ️ Supported Operations"):
    st.markdown(
        """
        - **Addition (+)** — A + B
        - **Subtraction (−)** — A − B
        - **Multiplication (×)** — A × B
        - **Division (÷)** — A ÷ B (B ≠ 0)
        - **Modulus (%)** — remainder of A ÷ B
        - **Percentage (%)** — A as a percentage of B
        - **Power (^)** — A raised to the power of B
        """
    )
