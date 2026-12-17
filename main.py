"""Perfect Iced Matcha Latte: writes one short recipe to /output/entry.txt.

The recipe is calibrated for one glass: a strong ceremonial matcha base
(4 g matcha whisked with 50 g water) layered over sweetened milk and ice,
so the matcha flavour stays vivid even as the ice slowly melts.
"""

import os
import shutil

ENTRY = """Perfect Iced Matcha Latte (1 glass)
4g ceremonial matcha, 50g water, 180g milk, 12g honey, 120g ice.
1. Sift matcha into a bowl. Add water and whisk in a fast W motion for 20-30 seconds until smooth and lightly frothy, with no clumps.
2. Stir honey into the milk in a glass until dissolved, then add the ice.
3. Pour the matcha slowly over the back of a spoon onto the milk for clean layers. Stir before drinking.
Tip: Use 75\u00b0C water; hotter water makes ceremonial matcha bitter.
"""


def main() -> None:
    """Write the recipe to the output directory, cleaning its contents only."""
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(ENTRY) <= 500, "entry must be 1-500 characters"
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
