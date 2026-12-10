#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — writes the recipe to /output/entry.txt.

Stdlib only, deterministic, no network, no reads outside the repo.
"""

import os

RECIPE = """SAUVAGE AT HOME — 10 ml EDP, 20% (inspired-by, not the commercial formula).
CONCENTRATE, 40 drops (2 ml): bergamot EO 14 (bright citrus top), lavender EO 8 (clean floral heart), Sichuan pepper EO 4 (tingling spice), star anise EO 3 (sweet warmth), ambroxan 10% 6 (amber-wood base), vanilla absolute 10% 5 (soft sweetness).
1. Blend in a dark glass bottle, base to top — ambroxan, vanilla, lavender, anise, pepper, bergamot — so the volatile top notes are not lost.
2. Macerate 48 h sealed in the dark, swirling once a day; the pepper and anise round off.
3. Add 8 ml perfumer's alcohol, shake 30 s.
4. Mature 14 days, dark, shaking daily; chill 24 h, filter if hazy. Final: 10 ml EDP at 20%.
SAFETY: patch test a diluted drop on the inner forearm, wait 24 h. Ethanol is flammable — no open flame, ventilate well. Store in dark glass, cool, upright, away from sun and children; not on broken skin or near eyes.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
