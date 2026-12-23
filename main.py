#!/usr/bin/env python3
"""Write the elevator's one-line excuse to /output/entry.txt."""
import os

LINE = (
    "I stopped between floors 6 and 7 because Gary from 7 hammers my "
    "CLOSE DOOR button before anyone boards \u2014 congratulations, Gary, now "
    "nobody's going anywhere."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
