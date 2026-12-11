"""Emit one deterministic, beginner-friendly donut recipe as UTF-8."""

import os
from pathlib import Path


RECIPE = """Vanilla Cloud Rings | 8 donuts + holes
Dough: 250g plain flour, 4g instant yeast, 30g sugar, 4g salt, 120g milk, 50g beaten egg, 30g soft butter. Fry: 900g neutral oil. Glaze: 100g icing sugar, 18g milk, 2g vanilla extract. Alternative: 60g sugar + 2g cinnamon.
1. Warm dough milk to 30°C. Mix flour, yeast, sugar, salt, milk and egg. Knead 5 min; add butter, knead 8-10 min until smooth and elastic.
2. Cover; rise at 26°C for 60-90 min until doubled.
3. Press out air; roll 1cm thick. Cut 8cm rings with 3cm holes; reroll scraps once. Cover on baking paper; proof at 26°C for 30-45 min until puffy; a light dent returns slowly.
4. Heat oil 4cm deep in an 18cm-wide tall pot (under half full) to 175°C. Fry 2 rings at a time, 90 sec per side until golden; fry holes 60 sec total, turning. Drain on a rack; cool 5 min.
5. Stir glaze smooth; dip warm tops, set 10 min. Or toss unglazed warm donuts in cinnamon sugar.
Tips: Use a thermometer. Lift rings gently off paper. Eat the same day.
"""


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(RECIPE.encode("utf-8"))


if __name__ == "__main__":
    main()
