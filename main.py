import os

LINE = """LUXURY VANILLA-COFFEE SIMMER SCENT (one room, ~2 hours)
Ingredients: 600ml water, 30g whole coffee beans lightly cracked, 1 vanilla pod split (or 2 tsp vanilla extract), 1 cinnamon stick, 3 strips orange peel, 1 tsp cocoa powder, 1/4 tsp fine salt, 1 tsp brown sugar.
1. Add everything to a small saucepan; bring just to a simmer, never a rolling boil, which turns coffee bitter.
2. Lowest heat, lid half on, 20 minutes before judging it.
3. Top up with 100ml hot water every 45 minutes; refresh with 10g beans and 1 tsp vanilla after 2 hours, then discard.
Scent: warm espresso softened by vanilla and cocoa, orange peel lifting the top like a hotel lobby at breakfast; salt and sugar round off bitterness. Room scent only - never on skin, never leave the pan unattended.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
