#!/usr/bin/env python3
"""Run: python3 test_perfume.py"""
from perfume import RECIPE, scaled, check

# The 10 ml recipe: 20 drops, every public note present, ~10% dilution.
assert sum(d for _, _, d in RECIPE) == 20
names = " ".join(n.lower() for _, n, _ in RECIPE)
for note in ["orange", "bergamot", "rose", "jasmine", "lychee",
             "patchouli", "vetiver", "vanilla", "musk"]:
    assert note in names, f"missing note: {note}"
# Mixing order is base -> heart -> top.
layers = [lay for lay, _, _ in RECIPE]
assert layers == sorted(layers, key=["base", "heart", "top"].index)
for size in (5, 10, 30, 100):
    rows, carrier = scaled(size)
    total, pct = check(rows, carrier, size)
    assert 5 <= pct <= 15, (size, pct)
print("all checks passed: 20 drops, 9/9 notes, base-heart-top order, safe dilution 5-100 ml")
