#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one single-line joke about Wi-Fi passwords to /output/entry.txt.
The line is embedded in this script (no external input file), so the
program works from any working directory.
"""

import os

LINE = "Our Wi-Fi password has twelve characters, one capital, and zero people in this house who know it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
