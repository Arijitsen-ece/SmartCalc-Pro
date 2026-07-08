"""
history.py
==========
Persistence layer for calculation history: append, load, filter, and clear
records stored in a local JSON file.

Each history record is a dict:
    {
        "timestamp": "2026-07-08 14:32:01",
        "module": "Basic Calculator",
        "expression": "5 + 3",
        "result": "8"
    }
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List

from utils.constants import HISTORY_FILE, MAX_HISTORY_RECORDS

HistoryRecord = Dict[str, str]


def _ensure_history_file_exists() -> None:
    """Create the history JSON file (and parent directory) if missing."""
    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not HISTORY_FILE.exists():
        HISTORY_FILE.write_text(json.dumps([]), encoding="utf-8")


def load_history() -> List[HistoryRecord]:
    """Load all calculation history records from disk.

    Returns:
        A list of history record dicts, most recent last. Returns an empty
        list if the file is missing or corrupted (fails safe rather than
        crashing the app).
    """
    _ensure_history_file_exists()
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            if isinstance(data, list):
                return data
            return []
    except (json.JSONDecodeError, OSError):
        return []


def save_history(records: List[HistoryRecord]) -> None:
    """Persist a full list of history records to disk, trimming to the
    configured maximum so the file doesn't grow unbounded.

    Args:
        records: The full list of records to save.
    """
    _ensure_history_file_exists()
    trimmed = records[-MAX_HISTORY_RECORDS:]
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(trimmed, file, indent=2)


def add_history_record(module: str, expression: str, result: str) -> None:
    """Append a single new calculation record to the history file.

    Args:
        module: Name of the calculator module (e.g. "Basic Calculator").
        expression: The expression/inputs that were calculated.
        result: The formatted result string.
    """
    records = load_history()
    records.append(
        {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "module": module,
            "expression": expression,
            "result": result,
        }
    )
    save_history(records)


def clear_history() -> None:
    """Delete all stored history records."""
    save_history([])


def delete_record(index: int) -> None:
    """Delete a single history record by its index in the loaded list.

    Args:
        index: Zero-based index of the record to remove.

    Raises:
        IndexError: If the index is out of range.
    """
    records = load_history()
    if not 0 <= index < len(records):
        raise IndexError("History record index out of range.")
    records.pop(index)
    save_history(records)


def filter_history_by_module(module: str) -> List[HistoryRecord]:
    """Return only the history records belonging to a specific module.

    Args:
        module: Module name to filter by (e.g. "Matrix Calculator").

    Returns:
        A filtered list of matching records.
    """
    return [record for record in load_history() if record.get("module") == module]
