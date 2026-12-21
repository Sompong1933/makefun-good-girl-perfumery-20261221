#!/usr/bin/env python3
"""Write a Good Girl inspired-by kitchen perfume recipe to /output/entry.txt.

Only the seven public notes are used, as cosmetic-grade fragrance oils or
absolutes sold under those note names, in perfumer's alcohol. The floral
heart (tuberose, jasmine sambac) carries the largest share, coffee and
cacao sit in the middle, and almond, tonka bean and vanilla form the sweet
base. Weights are checked to add up to a weighable 30 g batch at 15%
fragrance strength. Standard library only, no network.
"""

import os

# (note, grams) -- fragrance oils/absolutes, 4.5 g total.
NOTES = [
    ("tuberose", 0.9),
    ("jasmine sambac", 0.8),
    ("almond", 0.6),
    ("tonka bean", 0.6),
    ("vanilla", 0.6),
    ("coffee", 0.5),
    ("cacao", 0.5),
]
ALCOHOL_G = 25.5  # perfumer's alcohol; 30 g batch, 15% fragrance


def build_recipe() -> str:
    total = sum(g for _, g in NOTES) + ALCOHOL_G
    assert abs(total - 30.0) < 1e-9, total
    lines = [
        "Good Girl, Inspired — 30 g kitchen perfume (15% fragrance)",
        "Use cosmetic-grade oils/absolutes sold under these note names",
        "only; check each supplier's skin-safe limit, use less if lower.",
        "Weigh on a 0.1 g scale into a clean glass bottle:",
        "tuberose 0.9 g, jasmine sambac 0.8 g (bright floral heart);",
        "coffee 0.5 g, cacao 0.5 g (dark middle); almond 0.6 g,",
        "tonka bean 0.6 g, vanilla 0.6 g (sweet base); then perfumer's",
        "alcohol 25.5 g. Add base notes first, then florals, then coffee",
        "and almond last; swirl gently, cap, and shake 30 seconds.",
        "Macerate 14 days in a dark, cool cupboard, shaking once daily",
        "for the first week, then rest undisturbed 2 days. If cloudy,",
        "pour through a paper coffee filter into a labelled spray bottle.",
        "Patch test: one spray inside the elbow, wait 24 hours; stop if",
        "it itches, burns or reddens. Keep from eyes, broken skin and",
        "flames; never drink it. Wear 1-2 sprays: coffee-almond opens,",
        "tuberose-jasmine blooms, tonka-cacao-vanilla lingers warm.",
    ]
    text = "\n".join(lines)
    assert 1 <= len(text) <= 1000, len(text)
    for note, grams in NOTES:
        assert f"{note} {grams} g" in text, note
    return text


def main() -> None:
    text = build_recipe()
    out_path = os.environ.get("ENTRY_TXT", "/output/entry.txt")
    folder = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
