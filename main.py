#!/usr/bin/env python3
"""Entry for make.fun: One Line, The Moon's Review of Earth.

Writes ONE line (at most 140 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years.
"""

import os

LINE = "Four billion years of pulling your tides, and the best review I can give is: great oceans, terrible tenants."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 chars, not
    # only whitespace. Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
