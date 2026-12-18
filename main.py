"""Midnight Peanut Noodles: pantry recipe card entry."""

CARD = """Midnight Peanut Noodles (1 serving, 10 minutes)
Ingredients: 100 g spaghetti or 85 g instant noodles (discard seasoning); 2 tbsp (32 g) peanut butter; 1 tbsp soy sauce; 2 tsp vinegar; 2 tsp sugar; 1 tsp chili oil or 1/2 tsp chili flakes; 1/2 tsp garlic powder (optional); 80 ml hot noodle water.
Method:
1. Boil noodles in salted water: spaghetti 8-9 minutes, instant 3 minutes. Scoop out 120 ml cooking water before draining.
2. Meanwhile whisk peanut butter, soy, vinegar, sugar, chili and garlic in your eating bowl until stiff.
3. Hot noodle-water emulsion: whisk in 60 ml hot water 1 tbsp at a time. It seizes, then turns glossy like thin cream; add up to 20 ml more.
4. Drain, add noodles to the bowl, toss 30 seconds until strands shine. Rest 1 minute; sauce thickens and clings.
Pro tip: add the starchy water hot and in stages. Cold water, or all at once, splits peanut sauce into oil and paste instead of a coating.
"""


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(CARD)


if __name__ == "__main__":
    main()
