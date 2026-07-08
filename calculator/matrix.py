"""
matrix.py
=========
Core logic for the Matrix Calculator: addition, subtraction, multiplication,
transpose, determinant, inverse, and rank — all backed by NumPy.
"""

from __future__ import annotations

from typing import List

import numpy as np


def _to_array(matrix: List[List[float]]) -> np.ndarray:
    """Convert a nested Python list into a NumPy array of floats."""
    return np.array(matrix, dtype=float)


def add_matrices(matrix_a: List[List[float]], matrix_b: List[List[float]]) -> np.ndarray:
    """Return the element-wise sum of two matrices.

    Raises:
        ValueError: If the matrices have mismatched dimensions.
    """
    array_a, array_b = _to_array(matrix_a), _to_array(matrix_b)
    if array_a.shape != array_b.shape:
        raise ValueError("Matrices must have the same dimensions to add.")
    return array_a + array_b


def subtract_matrices(matrix_a: List[List[float]], matrix_b: List[List[float]]) -> np.ndarray:
    """Return the element-wise difference of two matrices (A - B).

    Raises:
        ValueError: If the matrices have mismatched dimensions.
    """
    array_a, array_b = _to_array(matrix_a), _to_array(matrix_b)
    if array_a.shape != array_b.shape:
        raise ValueError("Matrices must have the same dimensions to subtract.")
    return array_a - array_b


def multiply_matrices(matrix_a: List[List[float]], matrix_b: List[List[float]]) -> np.ndarray:
    """Return the matrix product of A and B.

    Raises:
        ValueError: If the number of columns in A does not match the number
            of rows in B.
    """
    array_a, array_b = _to_array(matrix_a), _to_array(matrix_b)
    if array_a.shape[1] != array_b.shape[0]:
        raise ValueError(
            "Number of columns in Matrix A must equal number of rows in Matrix B."
        )
    return array_a @ array_b


def transpose_matrix(matrix: List[List[float]]) -> np.ndarray:
    """Return the transpose of a matrix."""
    return _to_array(matrix).T


def determinant(matrix: List[List[float]]) -> float:
    """Return the determinant of a square matrix.

    Raises:
        ValueError: If the matrix is not square.
    """
    array = _to_array(matrix)
    if array.shape[0] != array.shape[1]:
        raise ValueError("Determinant is only defined for square matrices.")
    return float(np.linalg.det(array))


def inverse_matrix(matrix: List[List[float]]) -> np.ndarray:
    """Return the inverse of a square, non-singular matrix.

    Raises:
        ValueError: If the matrix is not square or is singular
            (determinant == 0).
    """
    array = _to_array(matrix)
    if array.shape[0] != array.shape[1]:
        raise ValueError("Inverse is only defined for square matrices.")
    if math_isclose_zero(np.linalg.det(array)):
        raise ValueError("Matrix is singular; inverse does not exist.")
    return np.linalg.inv(array)


def math_isclose_zero(value: float, tolerance: float = 1e-10) -> bool:
    """Return True if a float value is close enough to zero to be treated as 0."""
    return abs(value) < tolerance


def matrix_rank(matrix: List[List[float]]) -> int:
    """Return the rank of a matrix."""
    return int(np.linalg.matrix_rank(_to_array(matrix)))


def create_empty_matrix(rows: int, cols: int) -> List[List[float]]:
    """Create a rows x cols matrix filled with zeros (used to seed UI inputs)."""
    return [[0.0 for _ in range(cols)] for _ in range(rows)]
