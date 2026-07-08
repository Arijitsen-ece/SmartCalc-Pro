"""
scientific.py
=============
Core logic for the Scientific Calculator: roots, factorial, logarithms,
exponentials, trigonometric and inverse trigonometric functions, with
degree/radian mode support.

All functions are pure and independent of Streamlit.
"""

from __future__ import annotations

import math
from typing import Callable, Dict

from utils.constants import ANGLE_DEGREE
from utils.validators import validate_factorial_input, validate_non_negative, validate_non_zero


def square_root(value: float) -> float:
    """Return the square root of a non-negative number.

    Raises:
        ValueError: If value is negative.
    """
    validate_non_negative(value, "Value")
    return math.sqrt(value)


def factorial(value: int) -> int:
    """Return the factorial of a non-negative integer.

    Raises:
        ValueError: If value is negative or exceeds the safe upper bound.
    """
    validate_factorial_input(value)
    return math.factorial(value)


def logarithm_base10(value: float) -> float:
    """Return the base-10 logarithm of a positive number.

    Raises:
        ValueError: If value is not strictly positive.
    """
    if value <= 0:
        raise ValueError("Logarithm is only defined for positive numbers.")
    return math.log10(value)


def natural_log(value: float) -> float:
    """Return the natural logarithm (base e) of a positive number.

    Raises:
        ValueError: If value is not strictly positive.
    """
    if value <= 0:
        raise ValueError("Natural log is only defined for positive numbers.")
    return math.log(value)


def exponential(value: float) -> float:
    """Return e raised to the power of value."""
    return math.exp(value)


def get_pi() -> float:
    """Return the mathematical constant pi."""
    return math.pi


def get_e() -> float:
    """Return the mathematical constant e (Euler's number)."""
    return math.e


def reciprocal(value: float) -> float:
    """Return 1 / value.

    Raises:
        ValueError: If value is zero.
    """
    validate_non_zero(value, "Value")
    return 1 / value


def _to_radians_if_needed(value: float, angle_mode: str) -> float:
    """Convert value to radians if the current angle mode is degrees."""
    return math.radians(value) if angle_mode == ANGLE_DEGREE else value


def _from_radians_if_needed(value: float, angle_mode: str) -> float:
    """Convert a radian result back to degrees if the current mode is degrees."""
    return math.degrees(value) if angle_mode == ANGLE_DEGREE else value


def sine(value: float, angle_mode: str) -> float:
    """Return sin(value), interpreting value per the given angle mode."""
    return math.sin(_to_radians_if_needed(value, angle_mode))


def cosine(value: float, angle_mode: str) -> float:
    """Return cos(value), interpreting value per the given angle mode."""
    return math.cos(_to_radians_if_needed(value, angle_mode))


def tangent(value: float, angle_mode: str) -> float:
    """Return tan(value), interpreting value per the given angle mode.

    Raises:
        ValueError: If the tangent is undefined at that angle (cosine ~ 0).
    """
    radians_value = _to_radians_if_needed(value, angle_mode)
    if math.isclose(math.cos(radians_value), 0.0, abs_tol=1e-10):
        raise ValueError("Tangent is undefined at this angle.")
    return math.tan(radians_value)


def arcsine(value: float, angle_mode: str) -> float:
    """Return arcsin(value) in the given angle mode.

    Raises:
        ValueError: If value is outside [-1, 1].
    """
    if not -1 <= value <= 1:
        raise ValueError("arcsin is only defined for values between -1 and 1.")
    return _from_radians_if_needed(math.asin(value), angle_mode)


def arccosine(value: float, angle_mode: str) -> float:
    """Return arccos(value) in the given angle mode.

    Raises:
        ValueError: If value is outside [-1, 1].
    """
    if not -1 <= value <= 1:
        raise ValueError("arccos is only defined for values between -1 and 1.")
    return _from_radians_if_needed(math.acos(value), angle_mode)


def arctangent(value: float, angle_mode: str) -> float:
    """Return arctan(value) in the given angle mode."""
    return _from_radians_if_needed(math.atan(value), angle_mode)


# Dispatch table for functions that only need a single numeric input.
SIMPLE_FUNCTION_DISPATCH: Dict[str, Callable[[float], float]] = {
    "Square Root (√x)": square_root,
    "Logarithm (log₁₀)": logarithm_base10,
    "Natural Log (ln)": natural_log,
    "Exponential (eˣ)": exponential,
    "Reciprocal (1/x)": reciprocal,
}

# Dispatch table for functions that need value + angle mode.
TRIG_FUNCTION_DISPATCH: Dict[str, Callable[[float, str], float]] = {
    "sin": sine,
    "cos": cosine,
    "tan": tangent,
    "asin (sin⁻¹)": arcsine,
    "acos (cos⁻¹)": arccosine,
    "atan (tan⁻¹)": arctangent,
}
