"""Emit the chosen studio product-photo prompt recipe."""

import os
from pathlib import Path


def recipe_lines():
    opening = (
        "Photograph [PRODUCT] centered on [SURFACE] against [BACKGROUND], "
        "camera at [ANGLE] with [LENS], [LIGHTING] creating [SHADOW], "
        "styled with [ONE PROP], color-accurate, tack-sharp label, "
        "generous negative space, no people, no text, 1:1."
    )
    sample = (
        "Example: amber glass serum bottle on wet slate against deep teal, "
        "eye-level 100mm macro, diffused window light from left with soft "
        "shadow right, one eucalyptus leaf, label tack-sharp, no people, "
        "no text, 1:1."
    )
    return opening, sample


def destination_folder():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def place_entry():
    folder = destination_folder()
    folder.mkdir(parents=True, exist_ok=True)
    text = " ".join(recipe_lines())
    (folder / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    place_entry()
