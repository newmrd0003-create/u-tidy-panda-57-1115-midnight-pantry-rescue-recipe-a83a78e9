#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards.

One recipe card, 600-950 characters across several lines: spicy
peanut-miso noodles built only from cupboard staples, with exact
ratios, a timed step-by-step method a tired cook can follow in one
pass, and one pro tip (serve the sauce looser than looks right,
because hot noodles drink it as they sit).
"""

import os
from pathlib import Path

ENTRY = """\
MIDNIGHT PEANUT-MISO NOODLES (serves 1, 8 minutes)
You need: 1 pack instant ramen (85g, bin seasoning), 2 tbsp peanut butter, 1 tbsp soy sauce, 1 tsp miso or 1/2 stock cube, 1 tsp chili crisp, 1 tsp sugar, 1 tsp vinegar or lemon juice, 1 egg, handful of frozen peas, 1 tbsp oil.
1. Boil 600ml water. In your bowl, whisk peanut butter, soy, miso, chili, sugar and vinegar with 3 tbsp hot water until pourable.
2. Cook noodles 2 minutes, peas in for the last 60 seconds. Scoop out 120ml noodle water before draining: your sauce insurance.
3. Fry the egg in the oil in the same pot, 90 seconds, yolk runny (or poach 3 minutes in noodle water).
4. Toss noodles and peas through the sauce, loosening with noodle water 1 tbsp at a time until glossy and clinging, never soupy. Top with egg; break yolk over everything.
Pro tip: sauce first, noodles second, serve looser than looks right — hot noodles drink the sauce; it tightens in 30 seconds.
"""


def main() -> None:
    # Deterministic, stdlib-only, no network: one card in the brief's
    # 600-950 character band, safely under the 1000 hard cap.
    assert 600 <= len(ENTRY) <= 950, len(ENTRY)
    assert "Pro tip:" in ENTRY and "120ml" in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
