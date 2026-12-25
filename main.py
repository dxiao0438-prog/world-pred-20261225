#!/usr/bin/env python3
"""Write one funny, eerily plausible prediction about daily life in 2030."""

import os

ENTRY = (
    "In 2030, your dentist won't ask if you've been flossing; your "
    "toothbrush will have snitched since Tuesday, with charts."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    assert ENTRY.strip()
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
