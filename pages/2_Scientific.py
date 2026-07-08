"""
2_Scientific.py
================
Streamlit page: Scientific Calculator (sqrt, factorial, log, ln, exp, pi, e,
trigonometric & inverse trigonometric functions, degree/radian toggle).
"""

from __future__ import annotations

import streamlit as st

from calculator.history import add_history_record
from calculator.scientific import (
    SIMPLE_FUNCTION_DISPATCH,
    TRIG_FUNCTION_DISPATCH,
    get_e,
    get_pi,
)
from utils.constants import ANGLE_MODES
from utils.formatter import format_number
from utils.helpers import inject_custom_css, render_page_header, render_result_box
from utils.validators import validate_integer, validate_number

st.set_page_config(page_title="Scientific | SmartCalc Pro", page_icon="🔬", layout="wide")
inject_custom_css()
render_page_header(
    "Scientific Calculator",
    "Roots, logarithms, exponentials, factorials, constants, and full "
    "trigonometric support with degree/radian switching.",
    icon="🔬",
)

angle_mode = st.radio("Angle Mode", ANGLE_MODES, horizontal=True)

tab_functions, tab_trig, tab_constants = st.tabs(
    ["🧮 Functions", "📐 Trigonometry", "🔢 Constants"]
)

# --------------------------------------------------------------------------- #
# TAB 1 — Simple single-input functions (sqrt, log, ln, exp, reciprocal)
# --------------------------------------------------------------------------- #
with tab_functions:
    col_input, col_result = st.columns([1, 1], gap="large")

    with col_input:
        function_name = st.selectbox("Select Function", list(SIMPLE_FUNCTION_DISPATCH.keys()))
        value_raw = st.text_input("Value", value="0", key="simple_value")
        run_function = st.button("Compute", key="run_simple_function", use_container_width=True)

    with col_result:
        if run_function:
            try:
                value = validate_number(value_raw, "Value")
                result = SIMPLE_FUNCTION_DISPATCH[function_name](value)
                formatted_result = format_number(result)
                render_result_box("Result", formatted_result)
                add_history_record(
                    "Scientific Calculator", f"{function_name}({format_number(value)})", formatted_result
                )
            except ValueError as error:
                st.error(str(error))
        else:
            st.info("Select a function, enter a value, then click **Compute**.")

    st.divider()
    st.subheader("Factorial")
    fact_col_input, fact_col_result = st.columns([1, 1], gap="large")
    with fact_col_input:
        factorial_raw = st.text_input("Non-negative Integer", value="0")
        run_factorial = st.button("Compute Factorial", use_container_width=True)
    with fact_col_result:
        if run_factorial:
            try:
                from calculator.scientific import factorial as factorial_func

                integer_value = validate_integer(factorial_raw, "Value")
                result = factorial_func(integer_value)
                render_result_box("Result", str(result))
                add_history_record("Scientific Calculator", f"{integer_value}!", str(result))
            except ValueError as error:
                st.error(str(error))
        else:
            st.info("Enter a whole number and click **Compute Factorial**.")

# --------------------------------------------------------------------------- #
# TAB 2 — Trigonometric & inverse trigonometric functions
# --------------------------------------------------------------------------- #
with tab_trig:
    col_input, col_result = st.columns([1, 1], gap="large")

    with col_input:
        trig_function_name = st.selectbox("Select Function", list(TRIG_FUNCTION_DISPATCH.keys()))
        trig_value_raw = st.text_input(
            f"Angle/Value ({'degrees' if angle_mode == 'Degree' else 'radians'})",
            value="0",
        )
        run_trig = st.button("Compute", key="run_trig_function", use_container_width=True)

    with col_result:
        if run_trig:
            try:
                trig_value = validate_number(trig_value_raw, "Value")
                result = TRIG_FUNCTION_DISPATCH[trig_function_name](trig_value, angle_mode)
                formatted_result = format_number(result)
                render_result_box("Result", formatted_result)
                add_history_record(
                    "Scientific Calculator",
                    f"{trig_function_name}({format_number(trig_value)}) [{angle_mode}]",
                    formatted_result,
                )
            except ValueError as error:
                st.error(str(error))
        else:
            st.info("Select a trig function, enter a value, then click **Compute**.")

# --------------------------------------------------------------------------- #
# TAB 3 — Constants
# --------------------------------------------------------------------------- #
with tab_constants:
    metric_col_1, metric_col_2 = st.columns(2)
    with metric_col_1:
        st.metric(label="π (Pi)", value=format_number(get_pi(), precision=10))
    with metric_col_2:
        st.metric(label="e (Euler's Number)", value=format_number(get_e(), precision=10))
