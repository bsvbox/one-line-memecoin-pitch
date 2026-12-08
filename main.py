#!/usr/bin/env python3
"""One-Line Memecoin Pitch: TOP.

Writes a single text (coin name + one pitch sentence, 1-160 chars)
to /output/entry.txt. Deterministic, no network, no randomness.
"""
import os

ENTRY = "TOP: engineered to be bought at the exact moment you feel smartest."


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
