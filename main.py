#!/usr/bin/env python3
"""Pasar Pagi roll-on entrypoint: print the full recipe to stdout.

This is the kit-check entrypoint (``python3 main.py``). It prints the
complete recipe text — the same content as ``recipe.md`` — so the
20-drop formula, mixing order, method, and safety notes are visible
without opening another file. ``perfume.py`` remains the scaler for
other bottle sizes.

Usage:
    python3 main.py
"""

RECIPE_TEXT = """# Pasar Pagi — a Coco Mademoiselle-inspired roll-on

An original inspired-by blend, not a copy of the commercial formula. The twist:
Indonesian melati (jasmine sambac) and one drop of kenanga (ylang-ylang) share
the heart, while nilam (patchouli) and akar wangi (vetiver) — both classic
Indonesian aromatics — anchor the base. You get the same bright-citrus →
rose-jasmine-lychee → warm earthy-musk arc, with a morning-market floral
warmth that is its own idea.

**Makes:** one 10 ml roll-on, about 10% fragrance. **Time:** 10 minutes + resting.

## You need

- 10 ml glass roll-on bottle, small funnel or pipette, kitchen scale optional
- 9 ml fractionated coconut oil or jojoba oil (the carrier)
- Cosmetic-grade oils below. Use FCF (furanocoumarin-free) bergamot.

## Recipe — exactly 20 drops

Add in this order, base first so the heavy oils dissolve evenly:

**Base (add first)**
1. Patchouli / nilam essential oil — 2 drops
2. Vetiver / akar wangi essential oil — 1 drop
3. Vanilla fragrance oil or vanilla oleoresin — 2 drops
4. White musk fragrance oil — 1 drop

**Heart**
5. Rose geranium essential oil (the affordable rose note) — 3 drops
6. Jasmine sambac / melati fragrance or essential oil — 2 drops
7. Ylang-ylang / kenanga essential oil — 1 drop
8. Lychee fragrance oil — 2 drops

**Top (add last, they evaporate fastest)**
9. Sweet orange essential oil — 4 drops
10. Bergamot FCF essential oil — 2 drops

## Method

1. Put the 20 drops into the empty bottle in the order above.
2. Top up with 9 ml carrier oil, leaving a little headspace.
3. Cap, roll gently between your palms for 30 seconds. Do not shake hard.
4. Rest in a dark drawer: smell after 48 hours, best after 7 days
   (maceration). Roll once a day. The orange softens and the nilam-musk
   base comes forward.
5. Apply to pulse points: inner wrists and sides of the neck. One swipe
   each; oil perfume sits closer and lasts longer than a spray.

## Safety

- Patch test first: one swipe inside the elbow, wait 24 hours. Stop if it
  itches, reddens, or burns.
- Never apply undiluted essential oils to skin; this recipe is pre-diluted.
- FCF bergamot only, and keep perfumed skin out of strong sun for 12 hours.
- Keep away from eyes, broken skin, children, and pets. Not for ingestion.
- If pregnant, nursing, or on medication, check with a clinician first.
- Label the bottle with the date; use within 6 months.

## If one oil is missing

- No lychee oil: use 1 extra drop sweet orange + 1 extra drop melati.
- No white musk: use 1 extra drop vanilla. The base gets warmer, less clean.
- No kenanga: use 1 extra drop melati. You lose the twist, not the balance.
"""


def main():
    # Guard against an accidentally truncated recipe: the headline
    # total and every named note must be present before printing.
    lowered = RECIPE_TEXT.lower()
    for required in ("20 drops", "orange", "bergamot", "rose", "jasmine",
                     "lychee", "patchouli", "vetiver", "vanilla", "musk"):
        assert required in lowered, f"recipe text missing: {required}"
    print(RECIPE_TEXT)


if __name__ == "__main__":
    main()
