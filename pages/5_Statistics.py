"""
5_Statistics.py
================
Streamlit page: Statistics Calculator — mean, median, mode, variance,
standard deviation, min, max, and quartiles for a user-entered dataset.
"""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from calculator.history import add_history_record
from calculator.statistics import compute_full_summary
from utils.formatter import format_number
from utils.helpers import inject_custom_css, render_page_header
from utils.validators import validate_number_list

st.set_page_config(page_title="Statistics | SmartCalc Pro", page_icon="📊", layout="wide")
inject_custom_css()
render_page_header(
    "Statistics Calculator",
    "Enter a dataset to instantly compute mean, median, mode, variance, "
    "standard deviation, min/max, and quartiles.",
    icon="📊",
)

raw_data = st.text_area(
    "Enter numbers (comma, space, or newline separated)",
    value="4, 8, 15, 16, 23, 42",
    height=120,
)
compute_clicked = st.button("Compute Statistics", use_container_width=True)

if compute_clicked:
    try:
        data = validate_number_list(raw_data, "Dataset")
        summary = compute_full_summary(data)

        st.subheader("Summary Metrics")
        metric_cols = st.columns(4)
        metric_items = [
            ("Count", summary["Count"]),
            ("Mean", format_number(summary["Mean"])),
            ("Median", format_number(summary["Median"])),
            ("Mode", ", ".join(format_number(m) for m in summary["Mode"])),
            ("Min", format_number(summary["Min"])),
            ("Max", format_number(summary["Max"])),
            ("Range", format_number(summary["Range"])),
            ("IQR", format_number(summary["IQR"])),
        ]
        for index, (label, value) in enumerate(metric_items):
            with metric_cols[index % 4]:
                st.metric(label=label, value=value)

        st.subheader("Quartiles")
        quartile_cols = st.columns(3)
        with quartile_cols[0]:
            st.metric("Q1 (25th percentile)", format_number(summary["Q1"]))
        with quartile_cols[1]:
            st.metric("Q2 (50th percentile / Median)", format_number(summary["Q2"]))
        with quartile_cols[2]:
            st.metric("Q3 (75th percentile)", format_number(summary["Q3"]))

        st.subheader("Dispersion")
        dispersion_cols = st.columns(2)
        with dispersion_cols[0]:
            if "Sample Variance" in summary:
                st.metric("Sample Variance", format_number(summary["Sample Variance"]))
                st.metric("Sample Std Dev", format_number(summary["Sample Std Dev"]))
        with dispersion_cols[1]:
            st.metric("Population Variance", format_number(summary["Population Variance"]))
            st.metric("Population Std Dev", format_number(summary["Population Std Dev"]))

        st.subheader("Data Visualization")
        chart_dataframe = pd.DataFrame({"Index": range(1, len(data) + 1), "Value": data})
        figure = px.line(
            chart_dataframe, x="Index", y="Value", markers=True, template="plotly_dark"
        )
        figure.update_traces(line_color="#6C5CE7")
        figure.update_layout(margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(figure, use_container_width=True)

        add_history_record(
            "Statistics Calculator",
            f"Dataset of {len(data)} values",
            f"Mean={format_number(summary['Mean'])}",
        )

    except ValueError as error:
        st.error(str(error))
else:
    st.info("Enter your dataset above and click **Compute Statistics**.")
