"""
arithmetic.py
=============
Core logic for the Basic Calculator: addition, subtraction, multiplication,
division, modulus, percentage, and power operations.

All functions are pure (no Streamlit imports) so they can be unit-tested
independently of the UI layer.
"""

from __future__ import annotations

from utils.validators import validate_non_zero


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of two numbers (a - b)."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient of two numbers (a / b).

    Raises:
        ValueError: If ``b`` is zero.
    """
    validate_non_zero(b, "Divisor")
    return a / b


def modulus(a: float, b: float) -> float:
    """Return the remainder of a divided by b (a % b).

    Raises:
        ValueError: If ``b`` is zero.
    """
    validate_non_zero(b, "Divisor")
    return a % b


def percentage(a: float, b: float) -> float:
    """Return ``a`` as a percentage of ``b`` (a / b * 100).

    Raises:
        ValueError: If ``b`` is zero.
    """
    validate_non_zero(b, "Base value")
    return (a / b) * 100


def power(base: float, exponent: float) -> float:
    """Return ``base`` raised to the power of ``exponent``."""
    return base**exponent


# Operation-name -> function lookup, used by the Basic Calculator page to
# dispatch dynamically based on the selected operation label.
OPERATION_DISPATCH = {
    "Addition (+)": add,
    "Subtraction (−)": subtract,
    "Multiplication (×)": multiply,
    "Division (÷)": divide,
    "Modulus (%)": modulus,
    "Percentage (%)": percentage,
    "Power (^)": power,
}


def calculate(operation: str, a: float, b: float) -> float:
    """Dispatch to the correct arithmetic function based on operation label.

    Args:
        operation: One of the keys in ``OPERATION_DISPATCH`` (see
            ``utils.constants.BASIC_OPERATIONS``).
        a: First operand.
        b: Second operand.

    Returns:
        The computed result.

    Raises:
        ValueError: If the operation is unknown, or the underlying
            calculation raises (e.g. division by zero).
    """
    func = OPERATION_DISPATCH.get(operation)
    if func is None:
        raise ValueError(f"Unknown operation: {operation}")
    return func(a, b)
