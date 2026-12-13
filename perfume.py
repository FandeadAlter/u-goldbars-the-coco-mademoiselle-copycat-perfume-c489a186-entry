#!/usr/bin/env python3
"""Pasar Pagi roll-on: print the recipe or scale it to another bottle size.

Usage:
    python3 perfume.py            # the 10 ml recipe
    python3 perfume.py 30         # scale to a 30 ml bottle
"""
import sys

# (layer, ingredient, drops in the 10 ml bottle) -- in mixing order.
RECIPE = [
    ("base", "Patchouli / nilam essential oil", 2),
    ("base", "Vetiver / akar wangi essential oil", 1),
    ("base", "Vanilla fragrance oil or oleoresin", 2),
    ("base", "White musk fragrance oil", 1),
    ("heart", "Rose geranium essential oil", 3),
    ("heart", "Jasmine sambac / melati oil", 2),
    ("heart", "Ylang-ylang / kenanga essential oil", 1),
    ("heart", "Lychee fragrance oil", 2),
    ("top", "Sweet orange essential oil", 4),
    ("top", "Bergamot FCF essential oil", 2),
]
BASE_ML = 10.0
CARRIER_ML = 9.0
DROP_ML = 0.05  # standard dropper approximation


def scaled(bottle_ml):
    factor = bottle_ml / BASE_ML
    rows = [(layer, name, max(1, round(drops * factor))) for layer, name, drops in RECIPE]
    carrier = round(CARRIER_ML * factor, 1)
    return rows, carrier


def check(rows, carrier_ml, bottle_ml):
    total_drops = sum(d for _, _, d in rows)
    fragrance_ml = total_drops * DROP_ML
    pct = 100 * fragrance_ml / bottle_ml
    assert all(d >= 1 for _, _, d in rows), "every note must survive scaling"
    assert 5 <= pct <= 15, f"dilution {pct:.1f}% outside beginner-safe 5-15%"
    assert carrier_ml + fragrance_ml <= bottle_ml + 0.6, "overfills the bottle"
    return total_drops, pct


def main(argv):
    bottle_ml = float(argv[1]) if len(argv) > 1 else BASE_ML
    if not 5 <= bottle_ml <= 100:
        raise SystemExit("bottle size must be 5-100 ml")
    rows, carrier = scaled(bottle_ml)
    total, pct = check(rows, carrier, bottle_ml)
    print(f"Pasar Pagi roll-on — {bottle_ml:g} ml bottle, ~{pct:.0f}% fragrance")
    print("Add in order (base, heart, top), then top up with carrier oil:\n")
    layer = None
    for lay, name, drops in rows:
        if lay != layer:
            print(f"  {lay.upper()}")
            layer = lay
        print(f"    {drops:>3} drops  {name}")
    print(f"\n  {total} drops total + {carrier:g} ml fractionated coconut / jojoba oil")
    print("  Rest 48 hours minimum, best 7 days. Patch test 24 hours before use.")


if __name__ == "__main__":
    main(sys.argv)
