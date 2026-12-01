"""A complete donut recipe for 1 kg of high-protein flour.

Writes the recipe to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR,
default /output) for make.fun's Donut Duel: The 1 kg High-Protein Recipe.
"""

import os
import sys

LINE = (
    "1kg high-protein flour, 14g instant yeast, 120g sugar, 4 eggs, 400ml warm milk, "
    "100g soft butter, 12g salt. Mix flour, yeast and sugar; add eggs and milk, knead "
    "8 min; add butter and salt, knead 7 min until smooth. Proof 60 min until doubled. "
    "Roll 2cm thick, cut 9cm rings, proof 30 min. Fry at 175\u00b0C, 90 sec per side, until "
    "golden; drain on a rack. Glazes: vanilla - 150g icing sugar, 3 tbsp milk, 1 tsp "
    "vanilla; chocolate - 150g dark chocolate melted with 50ml cream. Tips: keep oil at "
    "175\u00b0C or donuts turn greasy; never over-proof or they collapse in the fryer; fry "
    "in small batches so the oil stays hot."
)
MAX_CHARS = 1000


def main():
    if len(LINE) > MAX_CHARS:
        sys.exit(f"line is {len(LINE)} chars, over the {MAX_CHARS} cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        written = f.read()
    if not written.strip() or len(written.strip()) > MAX_CHARS:
        sys.exit("entry.txt failed the gate: blank or over the cap")


if __name__ == "__main__":
    main()
