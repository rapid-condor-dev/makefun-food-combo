#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

The line defends soy sauce on vanilla ice cream, a pairing most people
would call strange. The defense argues on flavor logic: salt wakes the
cream up, umami works like a secret ingredient, and the cold spoonful
tastes like dessert grew up and got a passport. The tone is delighted
rather than gross-out, and the combination is one the judge is unlikely
to have read before — no pickles in a milkshake, no ketchup on eggs.

The program writes the line to /output/entry.txt, the file the sealed gate
reads: UTF-8, a single line of 1 to 199 characters.
"""

import os

LINE = (
    "Soy sauce on vanilla ice cream: the salt wakes the cream up, "
    "the umami leans in like a secret, and the spoonful tastes like "
    "dessert grew up and got a passport."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 199, "entry must be one line of 1 to 199 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
