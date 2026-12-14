"""Name a Tiny Holiday for Today.

Today is Monday, 2026-12-14, so the holiday turns Monday into a soft
landing instead of a crash: a warm mug, cozy socks, and pre-forgiveness
for the week ahead. The name is short and memorable, and every part of
the ritual can be done today, at noon, with things already at home.

Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""

import os

ENTRY = (
    "Soft Landing Monday: at noon, cradle a warm mug in both hands, "
    "wiggle your toes in your coziest socks, and pre-forgive the week."
)
MAX_CHARS = 140


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text and not text.isspace()
    text.encode("utf-8")
    assert "\n" not in text
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    print(f"chars={len(text)}/140")


if __name__ == "__main__":
    main()
