"""Midnight Pantry Rescue revision: tomato-egg rice bowl.

Writes one recipe card to /output/entry.txt. Angle change from the
peanut-noodle and shakshuka cards: only a tin, eggs and rice, ten
minutes, one pan, a memorable ratio, visual doneness cues a tired
cook can read at a glance, and a technique pro tip (undercook the
eggs, finish them in the sauce) rather than an ingredient trick.
"""

import os

MAX_CHARS = 1000
CARD = """MIDNIGHT TOMATO-EGG RICE — 10 min, 1 pan, serves 1
3 eggs · 1 Tbsp oil · 400g tin chopped tomatoes · 2 tsp sugar · 1/2 tsp salt · 2 tsp soy sauce · 200g microwave/cooked rice · pepper/chili
Ratio: 3 eggs : 400g tomato : 200g rice; sweet:salt = 4:1.
1. Whisk eggs with a pinch of salt. Heat oil, medium-high, till shimmering. Eggs in; push gently 30-40 sec to soft, glossy curds. Slide onto a plate, still wet.
2. Same pan, medium heat: tomatoes, sugar, rest of salt, soy. Simmer 4-5 min till thick, brick-red, oil beading at edges. Microwave rice 90 sec meanwhile.
3. Fold eggs back 15 sec only. Spoon over steaming rice; pepper/chili on top.
Silky eggs, sweet-tangy sauce, every grain coated. No shop, no chopping.
Pro tip: undercook eggs, finish in sauce — residual heat sets them custardy, never rubbery, and they drink up tomato instead of leaking water.
Swaps: passata for tomato · toast/noodles for rice · 1 Tbsp ketchup, skip sugar.
"""


def write_entry(path=None):
    """Write the card to path, defaulting to the grader's /output."""
    if path is None:
        path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CARD)
    return path


if __name__ == "__main__":
    write_entry()
