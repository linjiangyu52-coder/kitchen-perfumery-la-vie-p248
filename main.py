"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

Writes one short beginner recipe (under 800 characters) to
/output/entry.txt. An original kitchen blend built only from the
public notes: blackcurrant and pear on top; iris, jasmine and
orange blossom in the heart; praline, vanilla, patchouli and
tonka bean in the base. Not the proprietary formula.
"""

import os

TITLE = "Pear over Praline, Kitchen Batch (30.00 g)"

# (note, grams), added base-first so the sweet notes anchor the
# blend and the bright top notes go in last. Each amount is easy
# to weigh on a 0.01 g kitchen scale; nothing is below 0.25 g.
BASE = [
    ("praline accord", 1.20),
    ("vanilla abs. 10%", 1.00),
    ("tonka bean abs. 10%", 0.60),
    ("patchouli oil", 0.30),
]
HEART = [
    ("iris accord", 0.80),
    ("jasmine abs. 10%", 0.50),
    ("orange blossom abs. 10%", 0.40),
]
TOP = [
    ("blackcurrant accord", 0.35),
    ("pear accord", 0.25),
]
ALCOHOL_G = 24.60  # perfumer's alcohol, the carrier


def fmt(items):
    return ", ".join(f"{name} {grams:.2f} g" for name, grams in items)


def build_recipe():
    concentrate = sum(g for _, g in BASE + HEART + TOP)
    total = concentrate + ALCOHOL_G
    lines = [
        f"{TITLE} — original inspired-by blend, public notes only.",
        f"Base: {fmt(BASE)}.",
        f"Heart: {fmt(HEART)}.",
        f"Top: {fmt(TOP)}.",
        f"Carrier: perfumer's alcohol {ALCOHOL_G:.2f} g. "
        f"Total {total:.2f} g ({concentrate / total:.0%} fragrance). "
        "Abs. 10% = absolute pre-diluted 10% in alcohol.",
        "Mix: tare a clean glass bottle on a 0.01 g scale; add base, "
        "heart, then top, swirling after each. Rest 48 h, add the "
        "alcohol, shake gently.",
        "Macerate 14 days in the dark, shaking daily the first week; "
        "settle 2 days, then bottle.",
        "Safety: patch-test one drop on your inner elbow, wait 24 h "
        "before wearing, and stop if irritation appears.",
    ]
    return "\n".join(lines) + "\n"


def main():
    text = build_recipe()
    # The gate accepts 1-800 UTF-8 characters; fail loudly instead
    # of writing an entry that would be refused.
    assert 1 <= len(text) <= 800, f"entry is {len(text)} characters"
    for note in ("blackcurrant", "pear", "iris", "jasmine",
                 "orange blossom", "praline", "vanilla",
                 "patchouli", "tonka"):
        assert note in text, f"missing public note: {note}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
