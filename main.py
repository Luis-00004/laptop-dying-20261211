"""The funniest one-line thing a laptop said before dying.

Writes exactly one English line (1-120 characters, no trailing
newline) to /output/entry.txt, creating the parent directory if
needed. Any command-line arguments are ignored.
"""

import os

YEARS = 6
YEAR_WORDS = {6: "Six"}
OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 120


def dying_words():
    """Assemble the laptop's last words from its defining grievance:
    years spent with privacy tape over its webcam eye."""
    return (
        f"{YEAR_WORDS[YEARS]} years with tape over my eye, "
        "and you ask why I never saw it coming."
    )


def validate(line):
    assert MIN_LENGTH <= len(line) <= MAX_LENGTH, (
        f"line must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
        f"got {len(line)}"
    )
    assert "\n" not in line and "\r" not in line, "line must be one line"


def main():
    line = dying_words()
    validate(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
