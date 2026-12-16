"""Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe.

Gate: /output/entry.txt, UTF-8, 1-800 characters.
Notes only from the public list; concentrate 4.5 g in 30 g total = 15%.
"""

import os

# Revised: cedarwood leads the base so the drydown stays woody, not sweet.

ENTRY = (
    "Inspired-by, not the original: a fresh citrus-wood blend from the public notes only. "
    "Makes 30 g at 15%. Weigh into a clean glass vial, base first: cedarwood 1.0 g, "
    "sandalwood 0.8 g, incense 0.4 g; heart: ginger 0.5 g, mint 0.3 g; "
    "top: grapefruit 0.8 g, lemon 0.7 g. Concentrate totals 4.5 g. "
    "Add perfumer's alcohol 25.5 g, cap and swirl until clear. "
    "Macerate cool and dark 14 days, swirling daily; rest 7 more days, then decant into a spray bottle, leaving sediment behind. "
    "Too sharp? Next batch cut lemon to 0.5 g, add 0.2 g alcohol. "
    "Safety: patch-test one spray on your inner elbow, wait 24 hours; stop if it itches or reddens, "
    "keep off broken skin and away from eyes, flame and strong sun."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 800
    assert abs((1.0 + 0.8 + 0.4 + 0.5 + 0.3 + 0.8 + 0.7) - 4.5) < 1e-9
    assert abs(4.5 / 30.0 - 0.15) < 1e-9
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
