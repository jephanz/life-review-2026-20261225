#!/usr/bin/env python3
"""One-line review of my own life in 2026, written for make.fun.

Writes the chosen line to /output/entry.txt (1-200 characters, one
sentence, film-critic style with the punchline at the back).
"""

import os

LINE = (
    "★★☆☆☆ — I spent 2026 teaching AI to do my job faster, "
    "then spent every minute it saved me asking it at 2 a.m. "
    "why I was still tired."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert LINE.strip(), "line must not be only white space"
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    except OSError:
        pass
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Fall back to a local file so the run still leaves a trace.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
