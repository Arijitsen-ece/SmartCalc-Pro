"""
3_Graph_Plotter.py
===================
Streamlit page: Graph Plotter — enter a function of x (e.g. sin(x), x^2+5x,
exp(x)) and render it as an interactive Plotly chart.
"""

from __future__ import annotations

import streamlit as st

from calculator.graph import build_plot_figure, evaluate_expression, parse_expression
from calculator.history import add_history_record
from utils.helpers import inject_custom_css, render_page_header
from utils.validators import validate_function_expression

st.set_page_config(page_title="Graph Plotter | SmartCalc Pro", page_icon="📈", layout="wide")
inject_custom_css()
render_page_header(
    "Graph Plotter",
    "Enter any function of x — e.g. sin(x), x**2 + 5*x, exp(x) — and "
    "explore it on an interactive, zoomable chart.",
    icon="📈",
)

input_col, range_col_min, range_col_max = st.columns([2, 1, 1])

with input_col:
    expression_raw = st.text_input("f(x) =", value="sin(x)", placeholder="e.g. sin(x), x**2+5*x, exp(x)")
with range_col_min:
    x_min = st.number_input("X Min", value=-10.0, step=1.0)
with range_col_max:
    x_max = st.number_input("X Max", value=10.0, step=1.0)

plot_clicked = st.button("📊 Plot Function", use_container_width=True)

st.markdown(
    """
    <p class="smartcalc-muted">
    Supported: <code>+ - * / **</code> or <code>^</code> for power, <code>sqrt, log, ln, exp,
    sin, cos, tan, asin, acos, atan, sinh, cosh, tanh, pi, e, Abs</code>.
    </p>
    """,
    unsafe_allow_html=True,
)

if plot_clicked:
    try:
        validated_expression = validate_function_expression(expression_raw)
        parsed = parse_expression(validated_expression)
        x_values, y_values = evaluate_expression(parsed, x_min, x_max)
        figure = build_plot_figure(x_values, y_values, validated_expression)

        st.plotly_chart(figure, use_container_width=True)

        add_history_record(
            "Graph Plotter", f"f(x) = {validated_expression}, range [{x_min}, {x_max}]", "Plotted"
        )
    except ValueError as error:
        st.error(str(error))
else:
    st.info("Enter a function and click **Plot Function** to render the graph.")
