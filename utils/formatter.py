"""
formatter.py
============
Consistent, reusable formatting utilities for numbers, matrices, and
calculation results shown across the UI. Keeping formatting centralized
guarantees the whole app displays numbers the same way.
"""

from __future__ import annotations

from typing import List, Sequence, Union

from utils.constants import DECIMAL_PRECISION

Number = Union[int, float]


def format_number(value: Number, precision: int = DECIMAL_PRECISION) -> str:
    """Format a number for display, trimming trailing zeros.

    Args:
        value: The numeric value to format.
        precision: Number of decimal places to round to.

    Returns:
        A clean string representation, e.g. 3.0 -> "3", 3.14159265 -> "3.141593".
    """
    if isinstance(value, complex):
        return format_complex(value, precision)

    rounded = round(float(value), precision)
    # Show as integer if there's no meaningful fractional part.
    if rounded == int(rounded):
        return str(int(rounded))

    formatted = f"{rounded:.{precision}f}".rstrip("0").rstrip(".")
    return formatted


def format_complex(value: complex, precision: int = DECIMAL_PRECISION) -> str:
    """Format a complex number as 'a + bi' style string.

    Args:
        value: Complex number to format.
        precision: Decimal precision for both real and imaginary parts.

    Returns:
        Human-readable string, e.g. "2 + 3i" or "-1 - 4i".
    """
    real = round(value.real, precision)
    imag = round(value.imag, precision)
    sign = "+" if imag >= 0 else "-"
    return f"{format_number(real, precision)} {sign} {format_number(abs(imag), precision)}i"


def format_matrix(matrix: Sequence[Sequence[Number]], precision: int = DECIMAL_PRECISION) -> str:
    """Format a 2D matrix (list of lists) into an aligned text block.

    Args:
        matrix: 2D sequence of numbers.
        precision: Decimal precision for each cell.

    Returns:
        A newline-joined string with aligned columns.
    """
    formatted_rows: List[List[str]] = [
        [format_number(cell, precision) for cell in row] for row in matrix
    ]
    if not formatted_rows:
        return "[]"

    col_widths = [
        max(len(row[col]) for row in formatted_rows) for col in range(len(formatted_rows[0]))
    ]

    lines = []
    for row in formatted_rows:
        padded = [cell.rjust(col_widths[i]) for i, cell in enumerate(row)]
        lines.append("[ " + "  ".join(padded) + " ]")

    return "\n".join(lines)


def format_percentage(value: Number, precision: int = 2) -> str:
    """Format a numeric ratio as a percentage string, e.g. 0.256 -> '25.60%'."""
    return f"{round(float(value) * 100, precision)}%"


def format_scientific(value: Number, precision: int = DECIMAL_PRECISION) -> str:
    """Format a number in scientific notation, e.g. 123456 -> '1.234560e+05'."""
    return f"{float(value):.{precision}e}"


def truncate_expression(expression: str, max_length: int = 60) -> str:
    """Truncate a long math expression for compact display (e.g. in history).

    Args:
        expression: The full expression string.
        max_length: Maximum characters to keep before appending ellipsis.

    Returns:
        The original string, or a truncated version ending in "...".
    """
    if len(expression) <= max_length:
        return expression
    return expression[: max_length - 3] + "..."
