#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (<= 180 characters) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.

Deterministic: the sentence is a fixed constant. No wall clock, no
unseeded randomness, no network, no model calls, no environment secrets.

Why this upgrade wins the brief: toasting the dry block in brown butter
is a real, kitchen-tested trick a home cook can do tonight — the Maillard
edges bring nutty aroma and golden colour, and boiling in half the water
concentrates the broth so it coats each strand instead of pooling thin.
It is fresh (no egg, cheese or chilli oil) and it arrives through aroma,
texture, heat and taste in a single sentence.
"""

import os

ENTRY = (
    "Toast the dry noodle block in brown butter until its edges turn "
    "golden, then boil it in half the water so the nutty, glossy broth "
    "clings to every strand."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text == text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
