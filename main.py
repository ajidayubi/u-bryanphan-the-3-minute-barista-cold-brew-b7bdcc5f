"""Cold brew concentrate recipe entry.

Writes one short recipe to /output/entry.txt: exact grams of coffee
and water at a 1:5 ratio, a breadcrumb-size coarse grind cue, a
16-hour fridge steep, a 1:2 dilution, and the anti-bitterness secret
of never squeezing the grounds when straining, so the bitter oils
stay in the filter instead of the cup.
"""

import os

RECIPE = (
    "100g coarse coffee (breadcrumb-size) + 500g cold filtered water "
    "(1:5) in a jar. Stir, cover, steep 16h in fridge. Strain; never "
    "squeeze grounds: bitter oils stay out. Dilute 1:2."
)


def main():
    assert 1 <= len(RECIPE) <= 180
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
