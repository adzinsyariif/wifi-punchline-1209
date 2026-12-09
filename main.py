#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one single-line joke about Wi-Fi passwords to /output/entry.txt.
The line is embedded in this script (no external input file), so the
program works from any working directory.
"""

import os

LINE = "Our Wi-Fi password is twelve characters, one capital, and known to zero people in this house."


def main() -> None:
    # Gate self-check: UTF-8, one line, 1-140 characters, not only whitespace.
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, must be 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
