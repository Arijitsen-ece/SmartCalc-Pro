"""
6_Unit_Converter.py
====================
Streamlit page: Unit Converter — length, weight, temperature, area, volume,
time, and speed.
"""

from __future__ import annotations

import streamlit as st

from calculator.converter import (
    convert_area,
    convert_length,
    convert_speed,
    convert_temperature,
    convert_time,
    convert_volume,
    convert_weight,
)
from calculator.history import add_history_record
from utils.constants import (
    AREA_UNITS,
    LENGTH_UNITS,
    SPEED_UNITS,
    TEMPERATURE_UNITS,
    TIME_UNITS,
    VOLUME_UNITS,
    WEIGHT_UNITS,
)
from utils.formatter import format_number
from utils.helpers import inject_custom_css, render_page_header, render_result_box
from utils.validators import validate_number

st.set_page_config(page_title="Unit Converter | SmartCalc Pro", page_icon="🔁", layout="wide")
inject_custom_css()
render_page_header(
    "Unit Converter",
    "Convert between length, weight, temperature, area, volume, time, "
    "and speed units instantly.",
    icon="🔁",
)

# Maps each category label to (unit-collection, conversion-function).
CATEGORY_CONFIG = {
    "Length": (LENGTH_UNITS, convert_length),
    "Weight": (WEIGHT_UNITS, convert_weight),
    "Temperature": (TEMPERATURE_UNITS, convert_temperature),
    "Area": (AREA_UNITS, convert_area),
    "Volume": (VOLUME_UNITS, convert_volume),
    "Time": (TIME_UNITS, convert_time),
    "Speed": (SPEED_UNITS, convert_speed),
}

category = st.selectbox("Category", list(CATEGORY_CONFIG.keys()))
unit_collection, convert_function = CATEGORY_CONFIG[category]
unit_names = list(unit_collection.keys()) if isinstance(unit_collection, dict) else unit_collection

input_col, from_col, to_col = st.columns([1, 1, 1])
with input_col:
    value_raw = st.text_input("Value", value="1")
with from_col:
    from_unit = st.selectbox("From", unit_names, index=0)
with to_col:
    default_to_index = 1 if len(unit_names) > 1 else 0
    to_unit = st.selectbox("To", unit_names, index=default_to_index)

convert_clicked = st.button("Convert", use_container_width=True)

if convert_clicked:
    try:
        value = validate_number(value_raw, "Value")
        result = convert_function(value, from_unit, to_unit)
        formatted_result = format_number(result)

        render_result_box(f"{format_number(value)} {from_unit} =", f"{formatted_result} {to_unit}")

        add_history_record(
            "Unit Converter",
            f"{format_number(value)} {from_unit} → {to_unit}",
            formatted_result,
        )
    except ValueError as error:
        st.error(str(error))
else:
    st.info("Enter a value, choose units, and click **Convert**.")
