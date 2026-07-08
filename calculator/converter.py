"""
converter.py
============
Core logic for the Unit Converter: length, weight, area, volume, time, and
speed use a shared multiplier-based conversion; temperature uses dedicated
offset-based formulas since it isn't a pure ratio.
"""

from __future__ import annotations

from utils.constants import (
    AREA_UNITS,
    LENGTH_UNITS,
    SPEED_UNITS,
    TIME_UNITS,
    VOLUME_UNITS,
    WEIGHT_UNITS,
)


def convert_by_factor(value: float, from_unit: str, to_unit: str, unit_table: dict) -> float:
    """Generic conversion using a base-unit multiplier table.

    Args:
        value: The numeric value to convert.
        from_unit: Source unit key (must exist in unit_table).
        to_unit: Target unit key (must exist in unit_table).
        unit_table: Dict mapping unit name -> multiplier relative to a base unit.

    Returns:
        The converted value.

    Raises:
        ValueError: If either unit is not found in the table.
    """
    if from_unit not in unit_table:
        raise ValueError(f"Unknown source unit: {from_unit}")
    if to_unit not in unit_table:
        raise ValueError(f"Unknown target unit: {to_unit}")

    value_in_base_unit = value * unit_table[from_unit]
    return value_in_base_unit / unit_table[to_unit]


def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a value between length units (mm, cm, m, km, in, ft, yd, mi)."""
    return convert_by_factor(value, from_unit, to_unit, LENGTH_UNITS)


def convert_weight(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a value between weight units (mg, g, kg, t, oz, lb)."""
    return convert_by_factor(value, from_unit, to_unit, WEIGHT_UNITS)


def convert_area(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a value between area units (m², km², ft², yd², acre, hectare)."""
    return convert_by_factor(value, from_unit, to_unit, AREA_UNITS)


def convert_volume(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a value between volume units (mL, L, m³, gallon, pint, cup)."""
    return convert_by_factor(value, from_unit, to_unit, VOLUME_UNITS)


def convert_time(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a value between time units (s, min, hr, day, week)."""
    return convert_by_factor(value, from_unit, to_unit, TIME_UNITS)


def convert_speed(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a value between speed units (m/s, km/h, mph, knot)."""
    return convert_by_factor(value, from_unit, to_unit, SPEED_UNITS)


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a value between Celsius, Fahrenheit, and Kelvin.

    Args:
        value: The numeric temperature value.
        from_unit: One of 'Celsius (°C)', 'Fahrenheit (°F)', 'Kelvin (K)'.
        to_unit: One of 'Celsius (°C)', 'Fahrenheit (°F)', 'Kelvin (K)'.

    Returns:
        The converted temperature value.

    Raises:
        ValueError: If either unit is not a recognized temperature unit,
            or the resulting Kelvin value would be below absolute zero.
    """
    # Step 1: convert source value to Celsius as the intermediate base.
    if from_unit == "Celsius (°C)":
        celsius = value
    elif from_unit == "Fahrenheit (°F)":
        celsius = (value - 32) * 5 / 9
    elif from_unit == "Kelvin (K)":
        celsius = value - 273.15
    else:
        raise ValueError(f"Unknown temperature unit: {from_unit}")

    if celsius < -273.15:
        raise ValueError("Temperature cannot be below absolute zero.")

    # Step 2: convert Celsius to the target unit.
    if to_unit == "Celsius (°C)":
        return celsius
    if to_unit == "Fahrenheit (°F)":
        return celsius * 9 / 5 + 32
    if to_unit == "Kelvin (K)":
        return celsius + 273.15
    raise ValueError(f"Unknown temperature unit: {to_unit}")
