"""
graph.py
========
Core logic for the Graph Plotter: parses a user-entered mathematical
expression with SymPy, samples it over a numeric range using NumPy, and
builds an interactive Plotly figure.
"""

from __future__ import annotations

from typing import Tuple

import numpy as np
import plotly.graph_objects as go
import sympy as sp

from utils.constants import COLOR_PRIMARY, COLOR_SECONDARY

# The symbol every user expression is parsed against.
_X = sp.symbols("x")

# Local namespace exposed to sympify so common function names resolve
# naturally (sin, cos, exp, sqrt, log, pi, etc.) without requiring the user
# to prefix them.
_SYMPY_LOCALS = {
    "x": _X,
    "pi": sp.pi,
    "e": sp.E,
    "sin": sp.sin,
    "cos": sp.cos,
    "tan": sp.tan,
    "asin": sp.asin,
    "acos": sp.acos,
    "atan": sp.atan,
    "sinh": sp.sinh,
    "cosh": sp.cosh,
    "tanh": sp.tanh,
    "sqrt": sp.sqrt,
    "log": sp.log,
    "ln": sp.log,
    "exp": sp.exp,
    "Abs": sp.Abs,
    "abs": sp.Abs,
}


def parse_expression(expression: str) -> sp.Expr:
    """Parse a user-entered string into a SymPy expression.

    Args:
        expression: Math expression using 'x' as the variable, e.g.
            "sin(x) + x**2" or "exp(x)".

    Returns:
        A SymPy expression object.

    Raises:
        ValueError: If the expression cannot be parsed, or references
            variables other than 'x'.
    """
    # Support the common '^' power notation by converting it to Python's '**'.
    normalized = expression.replace("^", "**")

    try:
        parsed = sp.sympify(normalized, locals=_SYMPY_LOCALS)
    except (sp.SympifyError, SyntaxError, TypeError) as exc:
        raise ValueError(f"Could not parse expression: {expression}") from exc

    free_symbols = parsed.free_symbols
    if free_symbols - {_X}:
        extra = ", ".join(str(sym) for sym in free_symbols - {_X})
        raise ValueError(f"Expression can only use 'x' as a variable (found: {extra}).")

    return parsed


def evaluate_expression(
    expression: sp.Expr, x_min: float, x_max: float, num_points: int = 500
) -> Tuple[np.ndarray, np.ndarray]:
    """Sample a SymPy expression across a numeric range.

    Args:
        expression: Parsed SymPy expression (single variable 'x').
        x_min: Lower bound of the x-range.
        x_max: Upper bound of the x-range.
        num_points: Number of sample points.

    Returns:
        A tuple (x_values, y_values) as NumPy arrays. Points where the
        function is undefined (e.g. division by zero) become NaN so Plotly
        renders a visual gap instead of crashing.

    Raises:
        ValueError: If x_min >= x_max.
    """
    if x_min >= x_max:
        raise ValueError("Minimum x must be less than maximum x.")

    numeric_func = sp.lambdify(_X, expression, modules=["numpy"])
    x_values = np.linspace(x_min, x_max, num_points)

    with np.errstate(divide="ignore", invalid="ignore"):
        try:
            y_values = numeric_func(x_values)
            # Some expressions (e.g. constants) return a scalar; broadcast it.
            if np.isscalar(y_values):
                y_values = np.full_like(x_values, float(y_values))
            y_values = np.asarray(y_values, dtype=float)
        except (TypeError, ValueError):
            # Fallback: evaluate point-by-point, marking failures as NaN.
            y_values = np.array(
                [_safe_eval_point(numeric_func, x) for x in x_values], dtype=float
            )

    return x_values, y_values


def _safe_eval_point(numeric_func, x_value: float) -> float:
    """Evaluate a lambdified function at a single point, returning NaN on failure."""
    try:
        result = numeric_func(x_value)
        return float(result)
    except (ValueError, ZeroDivisionError, OverflowError):
        return float("nan")


def build_plot_figure(
    x_values: np.ndarray, y_values: np.ndarray, expression_label: str
) -> go.Figure:
    """Build an interactive Plotly line chart for the plotted function.

    Args:
        x_values: Array of x sample points.
        y_values: Array of corresponding y values.
        expression_label: The original expression string, used as the trace name.

    Returns:
        A configured Plotly Figure with zoom/pan enabled.
    """
    figure = go.Figure()
    figure.add_trace(
        go.Scatter(
            x=x_values,
            y=y_values,
            mode="lines",
            name=f"f(x) = {expression_label}",
            line=dict(color=COLOR_PRIMARY, width=3),
        )
    )
    figure.update_layout(
        title=f"f(x) = {expression_label}",
        xaxis_title="x",
        yaxis_title="f(x)",
        template="plotly_dark",
        hovermode="x unified",
        margin=dict(l=40, r=20, t=60, b=40),
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
    )
    figure.update_xaxes(showgrid=True, gridcolor="rgba(255,255,255,0.08)", zeroline=True)
    figure.update_yaxes(showgrid=True, gridcolor="rgba(255,255,255,0.08)", zeroline=True)
    figure.add_hline(y=0, line_width=1, line_color=COLOR_SECONDARY, opacity=0.4)
    figure.add_vline(x=0, line_width=1, line_color=COLOR_SECONDARY, opacity=0.4)
    return figure
