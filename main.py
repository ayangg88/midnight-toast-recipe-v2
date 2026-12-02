#!/usr/bin/env python3
"""Midnight Toast v2 — Tahini Chocolate Halva.

Writes the recipe entry to /output/entry.txt, deterministically.
No network, no randomness, no input files.
"""

import os

RECIPE = "THE MIDNIGHT TOAST: Tahini Chocolate Halva. One thick slice of white bread. Tahini, cocoa powder, honey, flaky sea salt. Toast the bread until golden and still warm. Swirl together two tablespoons of tahini and a teaspoon of cocoa until it turns the colour of milk chocolate, then spread it thick, edge to edge. Drizzle a teaspoon of honey in slow ribbons and finish with a pinch of sea salt. First bite: nutty, fudgy, sesame-rich with a dark chocolate depth — like halva met a chocolate bar at midnight. Four pantry staples, three minutes, one unforgettable slice."


def main():
    assert 1 <= len(RECIPE) <= 600, f"entry length {len(RECIPE)} out of range"
    assert RECIPE == RECIPE.strip(), "entry must not start or end with whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Read back and confirm the file holds exactly the recipe, byte for byte.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == RECIPE, "entry.txt does not match the recipe"


if __name__ == "__main__":
    main()
