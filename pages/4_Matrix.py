"""
4_Matrix.py
===========
Streamlit page: Matrix Calculator — addition, subtraction, multiplication,
transpose, determinant, inverse, and rank, with a dynamic grid-based input.
"""

from __future__ import annotations

from typing import List

import streamlit as st

from calculator.history import add_history_record
from calculator.matrix import (
    add_matrices,
    determinant,
    inverse_matrix,
    matrix_rank,
    multiply_matrices,
    subtract_matrices,
    transpose_matrix,
)
from utils.formatter import format_matrix, format_number
from utils.helpers import inject_custom_css, render_page_header, render_result_box
from utils.validators import validate_matrix_dimension

st.set_page_config(page_title="Matrix Calculator | SmartCalc Pro", page_icon="🧩", layout="wide")
inject_custom_css()
render_page_header(
    "Matrix Calculator",
    "Addition, subtraction, multiplication, transpose, determinant, "
    "inverse, and rank — for matrices up to 10×10.",
    icon="🧩",
)


def render_matrix_input(label: str, rows: int, cols: int, key_prefix: str) -> List[List[float]]:
    """Render a grid of number inputs and return the resulting matrix.

    Args:
        label: Section label shown above the grid.
        rows: Number of rows to render.
        cols: Number of columns to render.
        key_prefix: Unique prefix for Streamlit widget keys.

    Returns:
        A 2D list of floats representing the entered matrix.
    """
    st.markdown(f"**{label}**")
    matrix: List[List[float]] = []
    for row_index in range(rows):
        row_cols = st.columns(cols)
        row_values: List[float] = []
        for col_index in range(cols):
            with row_cols[col_index]:
                cell_value = st.number_input(
                    " ",
                    value=0.0,
                    key=f"{key_prefix}_{row_index}_{col_index}",
                    label_visibility="collapsed",
                )
                row_values.append(cell_value)
        matrix.append(row_values)
    return matrix


dimension_col_1, dimension_col_2 = st.columns(2)
with dimension_col_1:
    rows_a = st.number_input("Matrix A — Rows", min_value=1, max_value=10, value=2, step=1)
    cols_a = st.number_input("Matrix A — Columns", min_value=1, max_value=10, value=2, step=1)
with dimension_col_2:
    rows_b = st.number_input("Matrix B — Rows", min_value=1, max_value=10, value=2, step=1)
    cols_b = st.number_input("Matrix B — Columns", min_value=1, max_value=10, value=2, step=1)

matrix_col_a, matrix_col_b = st.columns(2, gap="large")
with matrix_col_a:
    matrix_a = render_matrix_input("Matrix A", int(rows_a), int(cols_a), "matrix_a")
with matrix_col_b:
    matrix_b = render_matrix_input("Matrix B", int(rows_b), int(cols_b), "matrix_b")

st.divider()
operation = st.selectbox(
    "Select Operation",
    [
        "Addition (A + B)",
        "Subtraction (A − B)",
        "Multiplication (A × B)",
        "Transpose of A",
        "Determinant of A",
        "Inverse of A",
        "Rank of A",
    ],
)
compute_clicked = st.button("Compute", use_container_width=True)

if compute_clicked:
    try:
        validate_matrix_dimension(int(rows_a), int(cols_a))
        validate_matrix_dimension(int(rows_b), int(cols_b))

        if operation == "Addition (A + B)":
            result = add_matrices(matrix_a, matrix_b)
            render_result_box("A + B", "")
            st.code(format_matrix(result))
            record_value = format_matrix(result)

        elif operation == "Subtraction (A − B)":
            result = subtract_matrices(matrix_a, matrix_b)
            render_result_box("A − B", "")
            st.code(format_matrix(result))
            record_value = format_matrix(result)

        elif operation == "Multiplication (A × B)":
            result = multiply_matrices(matrix_a, matrix_b)
            render_result_box("A × B", "")
            st.code(format_matrix(result))
            record_value = format_matrix(result)

        elif operation == "Transpose of A":
            result = transpose_matrix(matrix_a)
            render_result_box("Aᵀ", "")
            st.code(format_matrix(result))
            record_value = format_matrix(result)

        elif operation == "Determinant of A":
            det_value = determinant(matrix_a)
            record_value = format_number(det_value)
            render_result_box("det(A)", record_value)

        elif operation == "Inverse of A":
            result = inverse_matrix(matrix_a)
            render_result_box("A⁻¹", "")
            st.code(format_matrix(result))
            record_value = format_matrix(result)

        else:  # Rank of A
            rank_value = matrix_rank(matrix_a)
            record_value = str(rank_value)
            render_result_box("rank(A)", record_value)

        add_history_record("Matrix Calculator", operation, record_value)

    except ValueError as error:
        st.error(str(error))
