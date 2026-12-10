"""Write the competition one-line joke to /output/entry.txt.

The joke is a single line of 109 characters, inside the competition gate
of 1-240 characters. Written as UTF-8 with no trailing newline, using
only the Python standard library and no network access.
"""

import os

TEXT = "My robot vacuum has started sighing at my crumbs, and this morning it left a chore list for me on the fridge."

MIN_LEN = 1
MAX_LEN = 240


def validate(text):
    """Check the entry text against the competition gate (1-240 chars)."""
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(
            f"entry text is {len(text)} characters, outside gate {MIN_LEN}-{MAX_LEN}"
        )
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")


def main():
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
