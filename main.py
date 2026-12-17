# Perfect Iced Matcha Latte in Grams: writes the entry text
# (469 characters, under the 500-character cap) to /output/entry.txt.
# Ratios: 4 g matcha whisked 1:15 in 75°C water, over 160 g milk.
# Standard library only; no network.
import os

ENTRY = """Perfect Iced Matcha Latte
4 g ceremonial matcha
60 g water at 75°C
160 g cold whole milk
10 g honey/sugar
120 g ice
1. Sift matcha into a bowl, add water, whisk fast in a W motion 20 seconds until glossy with fine foam.
2. Stir sweetener into milk. Fill glass with ice, pour in milk.
3. Pour matcha slowly over a spoon's back onto milk for clean layers. Stir to drink.
Tip: never boiling water—above 80°C matcha turns bitter; 1:15 matcha:water keeps it vivid, not thin."""


def main():
    assert 1 <= len(ENTRY) <= 500, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
