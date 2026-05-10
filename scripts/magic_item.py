#!/usr/bin/env python3
"""Roll a random magic item for the party.

Rarity is determined by party level using the Magic Item Rarities table
(DMG 2024 Ch. 7). Item is drawn from a theme table (Arcana / Armaments /
Implements / Relics).

Examples:
    python3 magic_item.py --party-level 5
    python3 magic_item.py --party-level 12 --theme armaments
    python3 magic_item.py --party-level 8 --count 4
"""

import argparse
import json
import random
import sys
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
THEMES = ["arcana", "armaments", "implements", "relics"]


def roll_rarity(party_level: int) -> str:
    r = random.randint(1, 100)
    if party_level <= 4:
        if r <= 54:  return "common"
        if r <= 91:  return "uncommon"
        return "rare"
    if party_level <= 10:
        if r <= 30:  return "common"
        if r <= 81:  return "uncommon"
        if r <= 98:  return "rare"
        return "very_rare"
    if party_level <= 16:
        if r <= 11:  return "common"
        if r <= 34:  return "uncommon"
        if r <= 70:  return "rare"
        if r <= 93:  return "very_rare"
        return "legendary"
    if r <= 20:  return "rare"
    if r <= 64:  return "very_rare"
    return "legendary"


def pick_item(items: dict, theme: str, rarity: str) -> str:
    pool = items["themes"].get(theme, {}).get(rarity, [])
    if pool:
        return random.choice(pool)
    # Fall back to closest rarity
    order = ["common", "uncommon", "rare", "very_rare", "legendary"]
    if rarity in order:
        idx = order.index(rarity)
        for offset in range(1, len(order)):
            for direction in (-1, 1):
                j = idx + direction * offset
                if 0 <= j < len(order):
                    pool = items["themes"].get(theme, {}).get(order[j], [])
                    if pool:
                        return f"{random.choice(pool)} (fallback rarity {order[j]})"
    return "Random magic item (consult DMG A-Z)"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--party-level", type=int, required=True, help="Party level (1-20)")
    p.add_argument("--theme", choices=THEMES, help="Treasure theme (random if omitted)")
    p.add_argument("--count", type=int, default=1, help="How many items to roll")
    p.add_argument("--seed", type=int, help="Random seed")
    p.add_argument("--json", action="store_true", help="Emit JSON")
    args = p.parse_args()

    if not 1 <= args.party_level <= 20:
        print("Error: party-level must be 1-20", file=sys.stderr)
        return 2

    if args.seed is not None:
        random.seed(args.seed)

    with open(DATA_DIR / "magic_items_by_theme.json") as f:
        items = json.load(f)

    results = []
    for _ in range(max(1, args.count)):
        rarity = roll_rarity(args.party_level)
        theme = args.theme or random.choice(THEMES)
        name = pick_item(items, theme, rarity)
        results.append({"theme": theme, "rarity": rarity, "item": name})

    if args.json:
        print(json.dumps({"party_level": args.party_level, "items": results}, indent=2))
    else:
        print(f"\nMagic items for level {args.party_level} party:")
        for i, r in enumerate(results, 1):
            print(f"  {i}. [{r['rarity']:<10}] [{r['theme']:<10}] {r['item']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
