#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes the expired-session one-liner to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output``), plus a local ``entry.txt`` copy beside this script.
"""

import os
from pathlib import Path

ENTRY = (
    "Your session has expired. Please log in again. Your cart, your "
    "half-finished form, and the last 40 minutes of your life have already "
    "checked out without you."
)


def write_entry() -> Path:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    local_copy = Path(__file__).resolve().parent / "entry.txt"
    local_copy.write_text(ENTRY, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
