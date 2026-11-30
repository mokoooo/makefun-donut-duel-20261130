#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe (u-gentle-marten-81-...-b7874731).

Writes exactly one fixed recipe text to the file the grader reads:

    <output dir>/entry.txt

The output dir is ``$MAKEFUN_OUTPUT_DIR`` when that variable is set
(the local-test convention) and ``/output`` otherwise (the sandbox).
The text is a constant, so the program is deterministic by
construction: run it twice and the two outputs are byte-identical.

Standard library only; no network; no arguments.

Recipe numbers (baker's percentages on 1 kg flour):
  hydration 55% (450 ml milk + 2 eggs ~100 g), instant yeast 1% (10 g),
  salt 1.9% (19 g), sugar 10% (100 g), butter 7% (70 g).
  Fry at 175 C, about 75 s per side; first proof ~75 min until doubled,
  second proof ~25 min after shaping.
"""

import os
import sys
from pathlib import Path

RECIPE = """Donut Duel: 1 kg High-Protein Flour Donuts — makes about 24.
Ingredients: 1 kg high-protein flour, 10 g instant yeast, 100 g sugar, 2 eggs (about 100 g), 450 ml warm milk, 70 g soft butter, 19 g salt.
Method: 1. Mix flour, yeast, sugar and salt. Beat in eggs and warm milk (35 C), then knead 10 min until smooth. Rest 15 min so the strong flour hydrates, then knead in butter until the dough is elastic and stretches thin without tearing, about 8 min. 2. Cover and prove 75 min at 25 C until doubled. 3. Roll to 1 cm thick, cut 10 cm rings, and prove 25 min at 25 C. 4. Fry in 5 cm of oil at 175 C, 75 s per side, until golden; drain on paper.
Toppings: (a) Vanilla glaze: 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla, stirred smooth. (b) Cinnamon sugar: 100 g sugar, 2 tsp cinnamon, rolled while warm.
Tips: (1) Keep oil at 175 C; too cool and donuts soak up grease. (2) Prove fully until doubled or they stay dense. (3) Cool 5 min before glazing so the glaze sets and the crumb stays soft."""
MAX_CHARS = 1000  # the gate's cap for entry.txt


def main() -> int:
    if not RECIPE.strip():
        print("entry text is blank or only white space", file=sys.stderr)
        return 1
    if len(RECIPE) > MAX_CHARS:
        print(f"entry text invalid: {len(RECIPE)} chars > cap {MAX_CHARS}",
              file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(RECIPE, encoding="utf-8")
    # Grader reads outputs as a different user than the entry process:
    # make the file world-readable (same fix as the news-image mkstemp case).
    os.chmod(entry_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
