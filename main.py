#!/usr/bin/env python3
"""Midnight Toast: Hot-Honey Butter Crunch.

Writes one short toast recipe to /output/entry.txt for make.fun's
The Midnight Toast Recipe Contest. Deterministic, stdlib-only:
the recipe is a fixed string, so every run writes byte-identical output.
"""

import os

RECIPE = """Midnight Toast: Hot-Honey Butter Crunch

One thick slice of sourdough, plus salted butter, honey, chilli flakes and flaky sea salt.

1. Toast the sourdough until the edges are deep gold and the middle stays soft.
2. While hot, spread on a thick knob of salted butter and let it melt into the crumb.
3. Drizzle a spoonful of honey over the top so it runs warm into the butter.
4. Scatter a pinch of chilli flakes and a pinch of flaky sea salt.

Silky, sweet, warmly spiced, with a salty crackle in every bite — eat it standing in the kitchen, straight off the board. No pan, no washing up."""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 600, f"recipe is {len(text)} chars, must be 1-600"
    assert text.strip(), "recipe must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
