"""Miso-Butter Omelette with Caramelised Onion and Gruyere.

Writes one complete omelette recipe to /output/entry.txt.
Deterministic: the same text is written on every run.
"""

import os
from pathlib import Path

RECIPE = """Miso-Butter Omelette with Caramelised Onion and Gruyère — silky, savoury, golden.
3 large eggs, room temp; 1 tsp white miso; 1 tbsp water; 15g butter; 1/2 onion, thinly sliced; 30g grated Gruyère; 1 tbsp chives; salt, pepper.
1 Melt half the butter in a 20cm pan, medium heat; cook onion 4 min till soft and golden. 2 Whisk eggs, miso, water 20 sec till blended. 3 Wipe pan; melt rest of butter, medium-low, till foaming. Pour in eggs; stir slowly 30 sec. 4 Edges set, centre glossy: scatter onion and Gruyère; cook 1 min. 5 Fold in thirds, slide out, rest 30 sec; scatter chives.
Variations: Kimchi-cheddar: 40g kimchi for onion, 30g cheddar for Gruyère. Smoked salmon: skip onion; 40g salmon, dill, 1 tbsp creme fraiche.
Tips: 1 Fluffy: room-temperature eggs, a spoon of water; whisk just till blended — overbeating toughens. 2 Golden: medium-low heat and foaming butter, never browned. 3 Never rubbery: lift it off while the centre shines; carry-over heat finishes it in 30 sec."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    assert RECIPE.strip(), "recipe must not be blank"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out = out_dir / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")
    print(f"Wrote {len(RECIPE)} characters to {out}")


if __name__ == "__main__":
    main()
