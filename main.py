"""Fridge Raid Breakfast: The $5 Student Recipe — make.fun entry.

Writes one complete recipe for a 10-minute, high-protein breakfast a
student can cook from a basic fridge: a catchy name, an ingredient
list with amounts, numbered steps in order and a rough protein figure
per serving, all inside 1000 characters. Cost is about $1.80 a
serving, well under the $5 title budget, and it needs one pan and a
hob. The protein is honest — two eggs plus Greek yogurt — and the
frozen spinach is the fridge-staple trick: it keeps for weeks, cooks
in two minutes and makes plain eggs taste like a real meal.

Entry for make.fun bounty
u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.
"""

import os

ENTRY = (
    "The 10-Minute Dorm Power Scramble (~$1.80, ~28g protein)\n"
    "Ingredients: 2 eggs; 1 slice bread; 1/2 cup Greek yogurt; "
    "1/2 cup frozen spinach; 1 tsp butter; salt, chilli flakes.\n"
    "1. Melt butter in a pan on medium heat; tip in the spinach and "
    "cook 2 min until wilted.\n"
    "2. Beat the eggs with a pinch of salt; pour over the spinach and "
    "stir gently for 2 min until just set.\n"
    "3. Toast the bread while the eggs finish; slide the scramble on top.\n"
    "4. Dollop the yogurt beside it, scatter chilli flakes, and eat "
    "straight away."
)

MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, must be 1-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}:")
    print(text)


if __name__ == "__main__":
    main()
