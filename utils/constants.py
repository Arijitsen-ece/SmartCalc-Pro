"""
constants.py
============
Central repository for every constant used throughout SmartCalc-Pro.

Keeping constants in one place means:
    * No "magic numbers/strings" scattered across the codebase.
    * A single source of truth for app metadata, styling, and conversion
      factors.
    * Easy maintenance — update a value once, it propagates everywhere.

This module should contain ONLY constants (no logic, no side effects).
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, Final, List

# --------------------------------------------------------------------------- #
# APP METADATA
# --------------------------------------------------------------------------- #
APP_NAME: Final[str] = "SmartCalc Pro"
APP_TAGLINE: Final[str] = "The All-in-One Intelligent Calculator Suite"
APP_VERSION: Final[str] = "1.0.0"
APP_AUTHOR: Final[str] = "Arijit Sen"
APP_GITHUB_URL: Final[str] = "https://github.com/Arijitsen-ece/SmartCalc-Pro"
APP_ICON: Final[str] = "🧮"

# --------------------------------------------------------------------------- #
# PATHS
# --------------------------------------------------------------------------- #
BASE_DIR: Final[Path] = Path(__file__).resolve().parent.parent
DATA_DIR: Final[Path] = BASE_DIR / "data"
ASSETS_DIR: Final[Path] = BASE_DIR / "assets"

HISTORY_FILE: Final[Path] = DATA_DIR / "history.json"
CONFIG_FILE: Final[Path] = DATA_DIR / "config.json"

LOGO_PATH: Final[Path] = ASSETS_DIR / "logo.png"
BANNER_PATH: Final[Path] = ASSETS_DIR / "banner.png"
FAVICON_PATH: Final[Path] = ASSETS_DIR / "favicon.ico"

# --------------------------------------------------------------------------- #
# MATH CONSTANTS
# --------------------------------------------------------------------------- #
MAX_FACTORIAL_INPUT: Final[int] = 170  # Beyond this, float overflow occurs
MAX_MATRIX_DIMENSION: Final[int] = 10  # UI-enforced cap for matrix size
DECIMAL_PRECISION: Final[int] = 6      # Default rounding precision

# --------------------------------------------------------------------------- #
# ANGLE MODES
# --------------------------------------------------------------------------- #
ANGLE_DEGREE: Final[str] = "Degree"
ANGLE_RADIAN: Final[str] = "Radian"
ANGLE_MODES: Final[List[str]] = [ANGLE_DEGREE, ANGLE_RADIAN]

# --------------------------------------------------------------------------- #
# BASIC CALCULATOR OPERATIONS
# --------------------------------------------------------------------------- #
OP_ADD: Final[str] = "Addition (+)"
OP_SUBTRACT: Final[str] = "Subtraction (−)"
OP_MULTIPLY: Final[str] = "Multiplication (×)"
OP_DIVIDE: Final[str] = "Division (÷)"
OP_MODULUS: Final[str] = "Modulus (%)"
OP_PERCENTAGE: Final[str] = "Percentage (%)"
OP_POWER: Final[str] = "Power (^)"

BASIC_OPERATIONS: Final[List[str]] = [
    OP_ADD,
    OP_SUBTRACT,
    OP_MULTIPLY,
    OP_DIVIDE,
    OP_MODULUS,
    OP_PERCENTAGE,
    OP_POWER,
]

# --------------------------------------------------------------------------- #
# UNIT CONVERTER CATEGORIES & FACTORS
# --------------------------------------------------------------------------- #
# Each category maps unit-name -> multiplier relative to a chosen BASE unit.
# Temperature is handled separately since it needs offset conversion, not
# pure multiplication.

LENGTH_UNITS: Final[Dict[str, float]] = {
    "Millimeter (mm)": 0.001,
    "Centimeter (cm)": 0.01,
    "Meter (m)": 1.0,
    "Kilometer (km)": 1000.0,
    "Inch (in)": 0.0254,
    "Foot (ft)": 0.3048,
    "Yard (yd)": 0.9144,
    "Mile (mi)": 1609.34,
}

WEIGHT_UNITS: Final[Dict[str, float]] = {
    "Milligram (mg)": 0.000001,
    "Gram (g)": 0.001,
    "Kilogram (kg)": 1.0,
    "Metric Ton (t)": 1000.0,
    "Ounce (oz)": 0.0283495,
    "Pound (lb)": 0.453592,
}

AREA_UNITS: Final[Dict[str, float]] = {
    "Square Meter (m²)": 1.0,
    "Square Kilometer (km²)": 1_000_000.0,
    "Square Foot (ft²)": 0.092903,
    "Square Yard (yd²)": 0.836127,
    "Acre": 4046.86,
    "Hectare": 10_000.0,
}

VOLUME_UNITS: Final[Dict[str, float]] = {
    "Milliliter (mL)": 0.001,
    "Liter (L)": 1.0,
    "Cubic Meter (m³)": 1000.0,
    "Gallon (US)": 3.78541,
    "Pint (US)": 0.473176,
    "Cup": 0.24,
}

TIME_UNITS: Final[Dict[str, float]] = {
    "Second (s)": 1.0,
    "Minute (min)": 60.0,
    "Hour (hr)": 3600.0,
    "Day": 86_400.0,
    "Week": 604_800.0,
}

SPEED_UNITS: Final[Dict[str, float]] = {
    "Meter/Second (m/s)": 1.0,
    "Kilometer/Hour (km/h)": 0.277778,
    "Mile/Hour (mph)": 0.44704,
    "Knot": 0.514444,
}

TEMPERATURE_UNITS: Final[List[str]] = ["Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)"]

CONVERTER_CATEGORIES: Final[Dict[str, Dict[str, float] | List[str]]] = {
    "Length": LENGTH_UNITS,
    "Weight": WEIGHT_UNITS,
    "Temperature": TEMPERATURE_UNITS,
    "Area": AREA_UNITS,
    "Volume": VOLUME_UNITS,
    "Time": TIME_UNITS,
    "Speed": SPEED_UNITS,
}

# --------------------------------------------------------------------------- #
# THEME / CSS COLORS
# --------------------------------------------------------------------------- #
COLOR_PRIMARY: Final[str] = "#6C5CE7"
COLOR_PRIMARY_DARK: Final[str] = "#4834D4"
COLOR_SECONDARY: Final[str] = "#00CEC9"
COLOR_BACKGROUND: Final[str] = "#0F1117"
COLOR_CARD_BG: Final[str] = "#1A1D29"
COLOR_TEXT: Final[str] = "#F5F6FA"
COLOR_MUTED: Final[str] = "#A0A3BD"
COLOR_SUCCESS: Final[str] = "#00B894"
COLOR_ERROR: Final[str] = "#D63031"
COLOR_WARNING: Final[str] = "#FDCB6E"

# --------------------------------------------------------------------------- #
# HISTORY
# --------------------------------------------------------------------------- #
MAX_HISTORY_RECORDS: Final[int] = 500  # Oldest entries are trimmed beyond this

# --------------------------------------------------------------------------- #
# LIBRARIES USED (displayed on About page)
# --------------------------------------------------------------------------- #
LIBRARIES_USED: Final[List[str]] = [
    "Streamlit",
    "NumPy",
    "SymPy",
    "Plotly",
    "Pandas",
]
