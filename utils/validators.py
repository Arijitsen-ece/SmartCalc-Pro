"""
validators.py
=============
Reusable input-validation helpers shared across every calculator module.

Each validator either returns a cleanly-typed value or raises a
``ValueError`` with a user-friendly message. Pages catch these exceptions
and render them with ``st.error`` instead of letting the app crash.
"""

from __future__ import annotations

from typing import List, Sequence

from utils.constants import MAX_FACTORIAL_INPUT, MAX_MATRIX_DIMENSION


def validate_number(value: str, field_name: str = "Value") -> float:
    """Convert a string to float, raising a clear error if invalid.

    Args:
        value: Raw string input from a Streamlit widget.
        field_name: Human-readable field name used in the error message.

    Returns:
        The parsed float value.

    Raises:
        ValueError: If the value cannot be parsed as a number.
    """
    if value is None or str(value).strip() == "":
        raise ValueError(f"{field_name} cannot be empty.")
    try:
        return float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{field_name} must be a valid number.") from exc


def validate_non_zero(value: float, field_name: str = "Value") -> float:
    """Ensure a numeric value is not zero (used for division/modulus).

    Raises:
        ValueError: If value equals zero.
    """
    if value == 0:
        raise ValueError(f"{field_name} cannot be zero.")
    return value


def validate_non_negative(value: float, field_name: str = "Value") -> float:
    """Ensure a numeric value is zero or positive (e.g. for sqrt, log).

    Raises:
        ValueError: If value is negative.
    """
    if value < 0:
        raise ValueError(f"{field_name} must be zero or a positive number.")
    return value


def validate_integer(value: str, field_name: str = "Value") -> int:
    """Convert a string to an integer, raising a clear error if invalid.

    Raises:
        ValueError: If the value is not a valid whole number.
    """
    try:
        float_value = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{field_name} must be a valid integer.") from exc
    if not float_value.is_integer():
        raise ValueError(f"{field_name} must be a whole number.")
    return int(float_value)


def validate_factorial_input(value: int) -> int:
    """Validate that an integer is within the safe factorial range.

    Raises:
        ValueError: If value is negative or exceeds the safe upper bound.
    """
    if value < 0:
        raise ValueError("Factorial is undefined for negative numbers.")
    if value > MAX_FACTORIAL_INPUT:
        raise ValueError(
            f"Factorial input must be ≤ {MAX_FACTORIAL_INPUT} to avoid overflow."
        )
    return value


def validate_matrix_dimension(rows: int, cols: int) -> None:
    """Validate matrix dimensions are within supported bounds.

    Raises:
        ValueError: If dimensions are non-positive or exceed the app limit.
    """
    if rows <= 0 or cols <= 0:
        raise ValueError("Matrix dimensions must be positive integers.")
    if rows > MAX_MATRIX_DIMENSION or cols > MAX_MATRIX_DIMENSION:
        raise ValueError(
            f"Matrix dimensions cannot exceed {MAX_MATRIX_DIMENSION}x{MAX_MATRIX_DIMENSION}."
        )


def validate_number_list(raw_text: str, field_name: str = "Data") -> List[float]:
    """Parse a comma/space/newline-separated string into a list of floats.

    Args:
        raw_text: Raw text from a textarea widget, e.g. "1, 2, 3.5".
        field_name: Human-readable field name for error messages.

    Returns:
        A list of parsed float values.

    Raises:
        ValueError: If the text is empty or contains non-numeric tokens.
    """
    if not raw_text or not raw_text.strip():
        raise ValueError(f"{field_name} cannot be empty.")

    # Normalize separators: replace newlines/commas with spaces, then split.
    normalized = raw_text.replace(",", " ").replace("\n", " ")
    tokens = [token for token in normalized.split(" ") if token.strip() != ""]

    if not tokens:
        raise ValueError(f"{field_name} must contain at least one number.")

    numbers: List[float] = []
    for token in tokens:
        try:
            numbers.append(float(token))
        except ValueError as exc:
            raise ValueError(f"'{token}' is not a valid number in {field_name}.") from exc

    return numbers


def validate_non_empty_sequence(data: Sequence, field_name: str = "Data") -> Sequence:
    """Ensure a sequence (list/tuple) has at least one element.

    Raises:
        ValueError: If the sequence is empty.
    """
    if len(data) == 0:
        raise ValueError(f"{field_name} must contain at least one value.")
    return data


def validate_function_expression(expression: str) -> str:
    """Perform a lightweight sanity check on a user-entered math expression
    before it is handed to SymPy for parsing.

    Args:
        expression: Raw string such as "sin(x) + x**2".

    Returns:
        The stripped expression string.

    Raises:
        ValueError: If the expression is empty or contains disallowed
            characters (basic guard; SymPy's parser does the heavy lifting).
    """
    if not expression or not expression.strip():
        raise ValueError("Function expression cannot be empty.")

    stripped = expression.strip()

    # Basic character whitelist to reduce the chance of unsafe input reaching
    # SymPy's parser. SymPy's `sympify` with these restrictions is safe for
    # standard math expressions.
    allowed_chars = set(
        "0123456789.+-*/^()xX ,piePIE"
        "sincotaglqrEXP"
        "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    )
    if not set(stripped).issubset(allowed_chars):
        raise ValueError("Function expression contains unsupported characters.")

    return stripped
