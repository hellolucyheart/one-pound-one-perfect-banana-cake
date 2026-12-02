"""One Pound, One Perfect Banana Cake - make.fun bounty entry.

Writes one complete classic banana cake recipe (one pound each of flour,
butter, sugar, eggs and very ripe bananas, amounts in pounds and grams) to
/output/entry.txt. Standard library only; no network, no randomness:
fully deterministic.
"""

import argparse
import hashlib
import os
import sys

MAX_CHARS = 1000
MIN_CHARS = 1

ENTRY = (
    "BANANA CAKE: Heat oven 350F (175C); butter a 9x5-in loaf pan. "
    "Cream 1 lb (454 g) butter + 1 lb (454 g) sugar 3 min until pale. "
    "Beat in 1 lb (454 g) eggs (9), one at a time. "
    "Mash 1 lb (454 g) very ripe, black-spotted bananas + 1 tsp vanilla. "
    "Fold in 1 lb (454 g) flour + 1 tsp baking soda + 1/2 tsp salt, "
    "alternating with the banana, until no flour shows. "
    "Bake 55-65 min until a skewer shows moist crumbs and the top springs back. "
    "Cool 10 min in pan, then on rack. "
    "Custardy crumb, caramelised-banana aroma, deep toffee-like banana in every bite.\n"
    "VARIATIONS: (1) Chocolate-chip walnut: fold in 100 g dark chips + "
    "80 g toasted walnuts. (2) Cinnamon streusel: top with 60 g brown sugar, "
    "40 g flour, 30 g cold butter + 1 tsp cinnamon.\n"
    "TIPS: (1) Moist crumb: use black-all-over bananas - starch turned to sugar "
    "and moisture. (2) Even rise: cream butter and sugar the full 3 min; "
    "trapped air lifts the cake. (3) Banana flavour: add 1 tbsp lemon juice "
    "to the mash; acid keeps banana bright through baking."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> list:
    """Return a list of gate failures for *text* (empty means valid)."""
    problems = []
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            f"entry is {len(text)} characters, gate needs "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        problems.append("entry must not be only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"entry is not valid UTF-8 text: {exc}")
    # The recipe must name all five one-pound ingredients, in pounds and grams.
    for ingredient in ("flour", "butter", "sugar", "eggs", "bananas"):
        if ingredient not in text.lower():
            problems.append(f"entry is missing ingredient: {ingredient}")
    if text.count("454 g") < 5:
        problems.append("each of the five ingredients needs its gram amount")
    return problems


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the banana cake entry.")
    parser.add_argument(
        "--output",
        default=OUTPUT_PATH,
        help="destination path (default: %(default)s)",
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="only validate the entry and print its length and sha256",
    )
    args = parser.parse_args()

    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    print(
        f"entry ok: {len(ENTRY)} characters, "
        f"sha256 {digest(ENTRY)}",
        file=sys.stderr,
    )
    if args.verify:
        return 0

    parent = os.path.dirname(args.output)
    if parent:
        try:
            os.makedirs(parent, exist_ok=True)
        except OSError as exc:
            print(f"error: cannot create {parent}: {exc}", file=sys.stderr)
            return 1
    try:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError as exc:
        print(f"error: cannot write {args.output}: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} characters to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
