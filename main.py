#!/usr/bin/env python3
"""Your Mom's Most Repeated Line - make.fun entry.

Writes one line to /output/entry.txt: the sentence my mom has repeated
ten thousand times, word for word the way she says it, every single
afternoon before maghrib.
"""

import os

ENTRY = "Pulang sebelum magrib, ya. Jangan sampai Ibu jemput pakai sendal jepit."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
