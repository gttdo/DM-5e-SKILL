#!/usr/bin/env python3
"""Roll D&D 5e (2024) treasure: individual treasure or treasure hoards.

Sources (DMG 2024 Ch. 4):
- Random Individual Treasure (per-monster pocket loot)
- Random Treasure Hoard (large caches)

Examples:
    python3 treasure.py --hoard --cr 8
    python3 treasure.py --individual --cr 3
    python3 treasure.py --hoard --cr 15 --party-level 14
    python3 treasure.py --hoard --cr 5 --theme arcana
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_json(name: str) -> dict:
    with open(DATA_DIR / name) as f:
        return json.load(f)


def cr_bracket(cr: float) -> str:
    if cr <= 4:
        return "0-4"
    if cr <= 10:
        return "5-10"
    if cr <= 16:
        return "11-16"
    return "17+"


def roll_dice(n: int, sides: int) -> int:
    return sum(random.randint(1, sides) for _ in range(n))


def roll_individual(cr: float) -> dict:
    bracket = cr_bracket(cr)
    if bracket == "0-4":
        amount = roll_dice(3, 6)
        return {"amount": amount, "currency": "GP", "formula": "3d6 GP"}
    if bracket == "5-10":
        amount = roll_dice(2, 8) * 10
        return {"amount": amount, "currency": "GP", "formula": "2d8 × 10 GP"}
    if bracket == "11-16":
        amount = roll_dice(2, 10) * 10
        return {"amount": amount, "currency": "PP", "formula": "2d10 × 10 PP"}
    amount = roll_dice(2, 8) * 100
    return {"amount": amount, "currency": "PP", "formula": "2d8 × 100 PP"}


def roll_hoard_monetary(cr: float) -> dict:
    bracket = cr_bracket(cr)
    if bracket == "0-4":
        gp = roll_dice(2, 4) * 100
        return {"amount_gp": gp, "formula": "2d4 × 100 GP"}
    if bracket == "5-10":
        gp = roll_dice(8, 10) * 100
        return {"amount_gp": gp, "formula": "8d10 × 100 GP"}
    if bracket == "11-16":
        gp = roll_dice(8, 8) * 1000
        return {"amount_gp": gp, "formula": "8d8 × 1,000 GP"}
    gp = roll_dice(6, 10) * 10000
    return {"amount_gp": gp, "formula": "6d10 × 10,000 GP"}


def roll_hoard_magic_item_count(cr: float) -> int:
    bracket = cr_bracket(cr)
    if bracket == "0-4":
        return max(0, roll_dice(1, 4) - 1)
    if bracket == "5-10":
        return roll_dice(1, 3)
    if bracket == "11-16":
        return roll_dice(1, 4)
    return roll_dice(1, 6)


def roll_magic_item_rarity(party_level: int) -> str:
    """Roll 1d100 to determine rarity by party level (DMG Ch. 7)."""
    roll = random.randint(1, 100)
    if party_level <= 4:
        if roll <= 54:
            return "common"
        if roll <= 91:
            return "uncommon"
        return "rare"
    if party_level <= 10:
        if roll <= 30:
            return "common"
        if roll <= 81:
            return "uncommon"
        if roll <= 98:
            return "rare"
        return "very_rare"
    if party_level <= 16:
        if roll <= 11:
            return "common"
        if roll <= 34:
            return "uncommon"
        if roll <= 70:
            return "rare"
        if roll <= 93:
            return "very_rare"
        return "legendary"
    if roll <= 20:
        return "rare"
    if roll <= 64:
        return "very_rare"
    return "legendary"


def random_magic_item(theme: str, rarity: str) -> str | None:
    items = load_json("magic_items_by_theme.json")["themes"]
    if theme not in items:
        return None
    pool = items[theme].get(rarity, [])
    if not pool:
        # Fall back to nearest rarity
        for fallback in ["uncommon", "common", "rare", "very_rare", "legendary"]:
            if items[theme].get(fallback):
                pool = items[theme][fallback]
                break
    if not pool:
        return None
    return random.choice(pool)


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--cr", type=float, required=True, help="Challenge Rating (use leader's CR for groups)")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--individual", action="store_true", help="Roll Individual Treasure (per monster)")
    g.add_argument("--hoard", action="store_true", help="Roll a Treasure Hoard")
    p.add_argument("--count", type=int, default=1, help="Number of monsters (for --individual group total)")
    p.add_argument("--party-level", type=int, default=None,
                   help="Party level (for hoard magic item rarity; defaults to CR-bracket midpoint)")
    p.add_argument("--theme", choices=["arcana", "armaments", "implements", "relics"], default=None,
                   help="Treasure theme for hoard magic items")
    p.add_argument("--seed", type=int, help="Random seed")
    p.add_argument("--json", action="store_true", help="Emit JSON")
    args = p.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    if args.individual:
        per = roll_individual(args.cr)
        total = per["amount"] * args.count
        result = {"mode": "individual", "cr": args.cr, "per_monster": per,
                  "count": args.count, "total": total, "currency": per["currency"]}
    else:
        # Hoard
        monetary = roll_hoard_monetary(args.cr)
        n_items = roll_hoard_magic_item_count(args.cr)
        # Use party level for rarity, else infer from CR
        level = args.party_level if args.party_level is not None else max(1, int(args.cr))
        themes = ["arcana", "armaments", "implements", "relics"]
        items = []
        for _ in range(n_items):
            rarity = roll_magic_item_rarity(level)
            theme = args.theme or random.choice(themes)
            name = random_magic_item(theme, rarity) or "Random magic item (consult DMG)"
            items.append({"theme": theme, "rarity": rarity, "item": name})
        result = {
            "mode": "hoard",
            "cr": args.cr,
            "monetary": monetary,
            "magic_item_count_roll": n_items,
            "magic_items": items,
        }

    if args.json:
        print(json.dumps(result, indent=2))
        return 0

    if args.individual:
        print(f"\nIndividual Treasure (CR {args.cr})")
        print(f"  Formula: {result['per_monster']['formula']}")
        print(f"  Per monster: {result['per_monster']['amount']} {result['per_monster']['currency']}")
        if args.count > 1:
            print(f"  ×{args.count} monsters = {result['total']} {result['currency']}")
    else:
        print(f"\nTreasure Hoard (CR {args.cr})")
        print(f"  Monetary: {result['monetary']['amount_gp']:,} GP  ({result['monetary']['formula']})")
        if result["magic_items"]:
            print(f"  Magic items ({result['magic_item_count_roll']}):")
            for i, item in enumerate(result["magic_items"], 1):
                print(f"    {i}. [{item['rarity']}] [{item['theme']}] {item['item']}")
        else:
            print("  No magic items in this hoard.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
