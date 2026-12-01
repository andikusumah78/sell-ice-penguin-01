"""Sell Ice to a Penguin in One Line entry.

Writes the pitch to /output/entry.txt (UTF-8, 1-199 chars, one line).
Pure Python 3.13 stdlib, deterministic, no network.
"""

import os

LINE = (
    "Forget the iceberg \u2014 this hand-chipped cube turns your puddle into prime "
    "waterfront property, and the seals next door already offered double. "
    "First cube's free, before the whole colony catches on."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, must be 1-199"
    assert text == text.strip() and text, "line must not be only whitespace"
    assert "\n" not in text and text.endswith("."), "entry must be one line ending with a period"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
