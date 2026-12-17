"""Midnight Pantry Rescue revision: one-pan smoky tomato-bean shakshuka.

Writes one recipe card to /output/entry.txt. Angle change from the
previous entry: a tin-and-eggs dish any kitchen already holds, a
memorable ratio, visual doneness cues for a bleary-eyed cook, and a
shorter card that scans in seconds.
"""

import os

MAX_CHARS = 1000
CARD = """SMOKY TOMATO-BEAN SHAKSHUKA — 17 min, 1 pan, serves 1
1 Tbsp olive oil · 1 onion (100g), sliced · 2 garlic cloves, sliced · 2 tsp smoked paprika · 1 tsp cumin · 1/2 tsp chili flakes · 400g can chopped tomatoes · 240g canned white beans, drained · 1 tsp sugar · 1/2 tsp salt · 3 medium eggs · 2 slices bread
Ratio: 400g tomatoes : 240g beans : 3 eggs; spices 4:2:1.
1. Medium heat: onion in oil 4 min, soft with golden edges. Garlic and spices in, 30 sec, brick-red and fragrant.
2. Tomatoes, beans, sugar, salt in. Simmer uncovered 6 min, stirring twice, until a spoon leaves a trail.
3. Make 3 wells, crack in eggs. Lid on, low heat, 4-5 min: whites set, yolks jammy.
4. Toast bread meanwhile. Break yolks into the smoky sauce and dunk: creamy beans, rich egg, crisp toast.
Pro tip: mash 2 Tbsp beans into the sauce (step 2) — it thickens like cream, so eggs sit on top, not sink.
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
