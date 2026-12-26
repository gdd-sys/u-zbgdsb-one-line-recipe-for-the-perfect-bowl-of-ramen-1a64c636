#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Bowl of Ramen.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3 standard library only; no network and no external files.
"""

import os

ENTRY = 'Warm the bowl; whisk 2 tbsp soy, 1 tsp miso, 1 tsp sesame oil and grated garlic, add 450ml chicken stock simmered 10 min with ginger, 120g ramen boiled 90 sec, a 6-min egg, scallions and chili oil.'

MAX_CHARACTERS = 200
REQUIRED_BEATS = ('soy', 'miso', 'sesame oil', '450ml', 'chicken stock', '10 min', 'ginger', '120g', '90 sec', '6-min egg', 'scallions', 'chili oil')


def output_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def validate_entry(text: str) -> str:
    """Return text unchanged, or raise ValueError if it breaks the gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(text)} characters; limit is {MAX_CHARACTERS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    quote_pairs = {'"': '"', "'": "'"}
    if len(text) >= 2 and quote_pairs.get(text[0]) == text[-1]:
        raise ValueError("entry must not be wrapped in quotation marks")
    if "  " in text:
        raise ValueError("entry must use single spaces")
    if not text.endswith("."):
        raise ValueError("entry must be one complete sentence")
    lowered = text.lower()
    for beat in REQUIRED_BEATS:
        if beat.lower() not in lowered:
            raise ValueError(f"entry is missing {beat}")
    return text


def write_entry(path: str = None, text: str = ENTRY) -> str:
    """Validate, write, and read back the entry; return what was read."""
    if path is None:
        path = output_path()
    validate_entry(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    validate_entry(written)
    if written != text:
        raise ValueError("readback does not match the entry that was written")
    return written


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
