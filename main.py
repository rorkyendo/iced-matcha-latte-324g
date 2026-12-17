#!/usr/bin/env python3
"""Iced matcha latte in grams, written for a 350 ml glass.

The proportions are the whole recipe: a small, strong whisk of
matcha in hot (never boiling) water, poured over sweetened cold
milk and ice so the drink layers instead of turning grey-green.
Everything is weighed, because spoons of matcha vary too much.
"""

import os

# Grams, in the order they meet the glass.
INGREDIENTS = {
    "ceremonial matcha": 4,
    "water": 60,
    "cold milk": 150,
    "honey": 10,
    "ice": 100,
}
WATER_CELSIUS = 75
GLASS_ML = 350

LINES = [
    "Iced Matcha Latte (350 ml glass, 324 g)",
    "Ceremonial matcha 4 g, water 60 g, cold milk 150 g, honey 10 g, ice 100 g.",
    "1. Sift matcha into a bowl, add water at 75°C, whisk fast in a W motion "
    "20-30 seconds until smooth and lightly frothy.",
    "2. Stir honey into milk in the glass, add ice, pour matcha slowly over "
    "the ice so it layers green on top; stir to drink.",
    "Tip: 75°C, never boiling — hotter water turns ceremonial matcha bitter "
    "and dull; this 1:15 whisk stays vivid once milk and ice dilute it.",
]


def check_recipe(text: str) -> None:
    """Guard the gate (1-500 chars) and the ratios the text claims."""
    assert 1 <= len(text) <= 500, len(text)
    matcha = INGREDIENTS["ceremonial matcha"]
    water = INGREDIENTS["water"]
    milk = INGREDIENTS["cold milk"]
    honey = INGREDIENTS["honey"]
    # 1:15 concentrate: strong enough to survive milk and meltwater.
    assert water == 15 * matcha
    # Milk at 2.5x the whisk water keeps it a latte, not green tea.
    assert milk * 2 == 5 * water
    # Honey sweetens at 1/15 of the milk without masking the matcha.
    assert honey * 15 == milk
    # 75 C extracts sweetness; boiling water scorches the powder.
    assert 70 <= WATER_CELSIUS <= 80
    total = sum(INGREDIENTS.values())
    assert total == 324
    # Headroom in the glass is what lets the ice hold the layer up.
    assert total < GLASS_ML
    for name, grams in INGREDIENTS.items():
        short = name.split()[-1]
        assert f"{short} {grams} g" in text, (name, grams)
    assert text.count("\n") == 5, "five lines plus a trailing newline"
    assert "W motion" in text and "layers green on top" in text
    # The temperature and ratio named in the text must match the
    # constants above, so the recipe can never drift from the code.
    assert f"{WATER_CELSIUS}°C" in text
    assert f"1:{water // matcha}" in text
    assert f"{GLASS_ML} ml" in text and f"{total} g" in text


def main() -> None:
    text = "\n".join(LINES) + "\n"
    check_recipe(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
