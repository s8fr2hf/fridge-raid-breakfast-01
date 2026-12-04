"""Fridge Raid Breakfast entry: write the recipe to /output/entry.txt.

Standard library only. The output directory comes from MAKEFUN_OUTPUT_DIR
when set, otherwise /output. The output file is written mode 0644.
"""

import os

RECIPE = """The Fridge-Raid Power Scramble

Ten minutes, one pan, zero washing-up dread: a fluffy, cheesy egg scramble piled on buttered toast, with spinach sneaked in for colour.

Ingredients (serves 1)
- 2 large eggs
- 1 slice of bread
- 30 g grated cheddar (any cheese works)
- A handful of frozen spinach (40 g)
- 1 tbsp Greek yogurt
- A knob of butter (about 10 g)
- Salt, black pepper, hot sauce if you have it

Steps
1. Melt the butter in a pan over medium heat. Toast the bread.
2. Tip in the frozen spinach with a splash of water; cook 1 minute until wilted, then press out the extra water with a spoon.
3. Beat the eggs with the yogurt, salt and pepper, then pour into the pan.
4. Stir gently for about 2 minutes until just set and creamy, then fold in the cheddar off the heat so it melts in.
5. Pile the scramble onto the toast, add hot sauce, and eat it straight away.

Protein: about 26 g per serving. Time: 10 minutes. Washing up: one pan."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    existed = os.path.isdir(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    if not existed:
        # Only a directory this program just created: make it world-readable
        # so the grader can read the output. Never chmod /output itself
        # or any directory the program did not create.
        os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
