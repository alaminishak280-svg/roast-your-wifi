#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal roast of the author's own Wi-Fi network to
/output/entry.txt, exactly as the competition gate requires.
"""

import os

LINE = (
    "My Wi-Fi swears it has five bars, then freezes mid-sentence \u2014 "
    "the only thing in my house that lies to my face and still expects "
    "me to pay the bill."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 180, "line must be 1-180 characters"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "line must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
