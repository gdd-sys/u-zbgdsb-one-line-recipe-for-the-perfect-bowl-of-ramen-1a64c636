#!/usr/bin/env python3
"""Emit the ramen entry: one cookable sentence, nothing else.

The competition gate accepts a single UTF-8 line of at most 200
characters. This module keeps that line as data, checks every rule
the brief implies before writing, and verifies the bytes on disk
match the line it meant to ship.
"""

from __future__ import annotations

import os
from pathlib import Path

# Serving order is the recipe's logic: tare first in a warmed bowl,
# then the measured broth, the timed noodles, and the toppings.
ENTRY = (
    "Warm the bowl; whisk 2 tbsp soy, 1 tsp miso, 1 tsp sesame oil "
    "and grated garlic, add 450ml chicken stock simmered 10 min with "
    "ginger, 120g ramen boiled 90 sec, a 6-min egg, scallions and "
    "chili oil."
)

MAX_CHARACTERS = 200

# Each beat is a concrete detail a cook needs tonight: seasoning,
# broth volume and simmer time, noodle weight and boil time, and
# the toppings that finish the bowl.
REQUIRED_BEATS = (
    "soy",
    "miso",
    "sesame oil",
    "450ml",
    "chicken stock",
    "10 min",
    "ginger",
    "120g",
    "90 sec",
    "6-min egg",
    "scallions",
    "chili oil",
)


def output_path() -> str:
    """Where the harness expects the entry, honouring its override."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return str(Path(folder) / "entry.txt")


def _shape_problems(text: str) -> list[str]:
    """Collect every way the line breaks the one-sentence shape."""
    problems: list[str] = []
    if text != text.strip():
        problems.append("surrounding whitespace")
    if "\n" in text or "\r" in text:
        problems.append("more than one line")
    if "  " in text:
        problems.append("double spaces")
    if len(text) >= 2 and text[0] in "\"'" and text[-1] == text[0]:
        problems.append("wrapping quotation marks")
    if not text.endswith("."):
        problems.append("no closing full stop")
    return problems


def validate_entry(text: str) -> str:
    """Return the line unchanged, or raise naming the first fault."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-blank text")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"entry runs to {len(text)} characters, "
            f"past the {MAX_CHARACTERS} limit"
        )
    problems = _shape_problems(text)
    if problems:
        raise ValueError("entry has " + ", ".join(problems))
    missing = [beat for beat in REQUIRED_BEATS if beat not in text]
    if missing:
        raise ValueError("entry leaves out: " + ", ".join(missing))
    return text


def write_entry(path: str | None = None, text: str = ENTRY) -> str:
    """Validate, write without a trailing newline, then read back."""
    target = Path(path) if path is not None else Path(output_path())
    validate_entry(text)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(text.encode("utf-8"))
    written = target.read_bytes().decode("utf-8")
    if written != text:
        raise ValueError("bytes on disk differ from the entry")
    return validate_entry(written)


def main() -> None:
    # A failure here must stay loud: a silent empty entry scores zero.
    write_entry()


__all__ = ["ENTRY", "MAX_CHARACTERS", "REQUIRED_BEATS",
           "output_path", "validate_entry", "write_entry", "main"]


if __name__ == "__main__":
    main()
