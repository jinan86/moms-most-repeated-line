#!/usr/bin/env python3
"""Entry: one line my mom repeats every afternoon before maghrib.

Writes the line verbatim to /output/entry.txt. Stdlib only, no network.
"""

LINE = "Pulang sebelum magrib, ya. Jangan sampai Ibu jemput pakai sendal jepit."

OUT_DIR = "/output"
OUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Gate: entry must be 1-200 characters, not whitespace only."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} outside 1-200 characters")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")


def write_entry() -> None:
    import os

    validate(LINE)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    write_entry()
