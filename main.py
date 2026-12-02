"""Golden Smoky Fried Rice -- make.fun entry.

Writes one complete fried rice recipe (<= 1000 chars) to /output/entry.txt.
"""

import os

HEADER = "GOLDEN SMOKY FRIED RICE"

INGREDIENTS = (
    "Rice: 3 cups cold day-old jasmine rice. Sauce: 1 tbsp light soy; "
    "1 tsp each dark soy, kecap manis, oyster sauce, sesame oil; "
    "1/2 tsp white pepper. Protein: 150g diced chicken. Veg: 1/2 cup peas, "
    "carrot. Egg: 2. Aromatics: 3 garlic, 2 shallots, 3 spring onions, "
    "1 tbsp ginger, 1 chilli."
)

UPGRADE = (
    "Upgrade: beat 1 yolk into the rice — grains fry golden and "
    "separate; top with chilli crunch."
)

STEPS = (
    "1. Mix sauce. 2. Wok HIGH till smoking; oil, chicken 3 min till "
    "browned; remove. 3. Garlic, shallot, ginger, chilli, 30 sec. 4. Rice in, "
    "press flat 2 min for char; toss 2 min. 5. Sauce round the edge, toss "
    "1 min. 6. Push aside, scramble eggs 1 min, fold in peas, carrot, "
    "chicken. 7. Off heat, spring onions, lime."
)

VARIATIONS = (
    "Variations: (1) Prawns + chilli crisp, no chicken. "
    "(2) Veggie: smoked tofu + edamame, extra kecap."
)

TIPS = (
    "Tips: (1) Day-old rice only — warm rice steams soggy. "
    "(2) Hot wok, never crowded — pure wok hei. "
    "(3) Sauce round the edge, never on top — it caramelises."
)


def build_entry():
    return "\n".join([HEADER, INGREDIENTS, UPGRADE, STEPS, VARIATIONS, TIPS])


def main():
    entry = build_entry()
    assert 1 <= len(entry) <= 1000, f"entry length {len(entry)} out of gate"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
