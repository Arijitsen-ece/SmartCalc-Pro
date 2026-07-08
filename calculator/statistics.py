"""
statistics.py
=============
Core logic for the Statistics Calculator: mean, median, mode, variance,
standard deviation, min, max, and quartiles — backed by NumPy/statistics
standard library for numerical correctness.
"""

from __future__ import annotations

import statistics as stats_lib
from typing import Dict, List, Union

import numpy as np

Number = Union[int, float]


def compute_mean(data: List[Number]) -> float:
    """Return the arithmetic mean of a list of numbers."""
    return float(np.mean(data))


def compute_median(data: List[Number]) -> float:
    """Return the median of a list of numbers."""
    return float(np.median(data))


def compute_mode(data: List[Number]) -> List[Number]:
    """Return the mode(s) of a list of numbers.

    Multiple modes are returned if the data is multimodal.
    """
    try:
        return [stats_lib.mode(data)]
    except stats_lib.StatisticsError:
        # multimode handles ties / multiple modes gracefully.
        return stats_lib.multimode(data)


def compute_variance(data: List[Number], sample: bool = True) -> float:
    """Return the variance of a list of numbers.

    Args:
        data: List of numeric values.
        sample: If True, computes sample variance (n-1 denominator);
            otherwise population variance (n denominator).

    Raises:
        ValueError: If sample variance is requested with fewer than 2 points.
    """
    if sample:
        if len(data) < 2:
            raise ValueError("Sample variance requires at least 2 data points.")
        return float(np.var(data, ddof=1))
    return float(np.var(data, ddof=0))


def compute_std_dev(data: List[Number], sample: bool = True) -> float:
    """Return the standard deviation of a list of numbers.

    Args:
        data: List of numeric values.
        sample: If True, computes sample std dev; otherwise population.

    Raises:
        ValueError: If sample std dev is requested with fewer than 2 points.
    """
    if sample:
        if len(data) < 2:
            raise ValueError("Sample standard deviation requires at least 2 data points.")
        return float(np.std(data, ddof=1))
    return float(np.std(data, ddof=0))


def compute_min(data: List[Number]) -> float:
    """Return the minimum value in the dataset."""
    return float(np.min(data))


def compute_max(data: List[Number]) -> float:
    """Return the maximum value in the dataset."""
    return float(np.max(data))


def compute_range(data: List[Number]) -> float:
    """Return the range (max - min) of the dataset."""
    return compute_max(data) - compute_min(data)


def compute_quartiles(data: List[Number]) -> Dict[str, float]:
    """Return Q1, Q2 (median), and Q3 using linear interpolation.

    Returns:
        A dict with keys 'Q1', 'Q2', 'Q3', and 'IQR'.
    """
    q1 = float(np.percentile(data, 25))
    q2 = float(np.percentile(data, 50))
    q3 = float(np.percentile(data, 75))
    return {"Q1": q1, "Q2": q2, "Q3": q3, "IQR": q3 - q1}


def compute_full_summary(data: List[Number]) -> Dict[str, object]:
    """Compute every supported statistic in one call for convenience.

    Args:
        data: List of numeric values (must contain at least one value).

    Returns:
        A dictionary containing all computed statistics, ready to be
        rendered as metric cards / tables in the UI.
    """
    quartiles = compute_quartiles(data)
    summary: Dict[str, object] = {
        "Count": len(data),
        "Mean": compute_mean(data),
        "Median": compute_median(data),
        "Mode": compute_mode(data),
        "Min": compute_min(data),
        "Max": compute_max(data),
        "Range": compute_range(data),
        "Q1": quartiles["Q1"],
        "Q2": quartiles["Q2"],
        "Q3": quartiles["Q3"],
        "IQR": quartiles["IQR"],
    }
    # Variance / std dev require at least 2 points for the sample formula.
    if len(data) >= 2:
        summary["Sample Variance"] = compute_variance(data, sample=True)
        summary["Sample Std Dev"] = compute_std_dev(data, sample=True)
    summary["Population Variance"] = compute_variance(data, sample=False)
    summary["Population Std Dev"] = compute_std_dev(data, sample=False)
    return summary
