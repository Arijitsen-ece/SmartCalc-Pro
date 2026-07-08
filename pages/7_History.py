"""
7_History.py
=============
Streamlit page: History — view, filter, and manage all past calculations
stored in data/history.json.
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

from calculator.history import clear_history, delete_record, load_history
from utils.helpers import inject_custom_css, render_page_header

st.set_page_config(page_title="History | SmartCalc Pro", page_icon="🕘", layout="wide")
inject_custom_css()
render_page_header(
    "Calculation History",
    "Every calculation you've run across every module, saved automatically.",
    icon="🕘",
)

records = load_history()

if not records:
    st.info("No calculations yet. Use any calculator module and your history will appear here.")
else:
    module_filter_options = ["All Modules"] + sorted({record["module"] for record in records})
    filter_col, clear_col = st.columns([3, 1])

    with filter_col:
        selected_module = st.selectbox("Filter by Module", module_filter_options)
    with clear_col:
        st.write("")  # vertical spacer to align button with selectbox
        st.write("")
        if st.button("🗑️ Clear All History", use_container_width=True):
            clear_history()
            st.success("History cleared.")
            st.rerun()

    filtered_records = (
        records if selected_module == "All Modules"
        else [record for record in records if record["module"] == selected_module]
    )

    st.markdown(f"**Showing {len(filtered_records)} record(s)**")

    # Display most recent first, keeping the original index for deletion.
    indexed_records = list(enumerate(records))
    indexed_filtered = [
        (index, record) for index, record in indexed_records if record in filtered_records
    ]
    indexed_filtered.reverse()

    for original_index, record in indexed_filtered:
        with st.container():
            info_col, delete_col = st.columns([6, 1])
            with info_col:
                st.markdown(
                    f"""
                    <div class="smartcalc-card">
                        <span class="smartcalc-badge">{record['module']}</span>
                        <span class="smartcalc-muted"> &nbsp;{record['timestamp']}</span>
                        <p style="margin: 0.4rem 0 0 0;"><strong>{record['expression']}</strong></p>
                        <p class="smartcalc-success" style="margin: 0;">= {record['result']}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with delete_col:
                if st.button("Delete", key=f"delete_{original_index}"):
                    delete_record(original_index)
                    st.rerun()

    st.divider()
    st.subheader("Export History")
    dataframe = pd.DataFrame(records)
    csv_bytes = dataframe.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download History as CSV",
        data=csv_bytes,
        file_name="smartcalc_history.csv",
        mime="text/csv",
        use_container_width=True,
    )
