#!/usr/bin/env python3
"""Suggest improvised environmental/effect damage scaled to party level.

Sources (DMG 2024 Ch. 2):
  • Improvising Damage table  (1d10 → 24d10 by severity of source)
  • Damage Severity and Level (Nuisance vs Deadly per level band)

Examples:
    python3 damage.py --level 7 --severity deadly
    python3 damage.py --level 3 --severity nuisance --roll
    python3 damage.py --custom 4d10 --roll
"""

import argparse
import json
import random
import re
import sys

LEVEL_TABLE = {
    "1-4":   {"nuisance": ("1d10",  5),  "deadly": ("2d10",  11)},
    "5-10":  {"nuisance": ("2d10",  11), "deadly": ("4d10",  22)},
    "11-16": {"nuisance": ("4d10",  22), "deadly": ("10d10", 55)},
    "17-20": {"nuisance": ("10d10", 55), "deadly": ("18d10", 99)},
}

IMPROV_TABLE = [
    ("1d10",  "Burned by coals, hit by a falling bookcase, pricked by a poison needle"),
    ("2d10",  "Struck by lightning, stumbling into a firepit"),
    ("4d10",  "Hit by falling rubble in a collapsing tunnel, tumbling into a vat of acid"),
    ("10d10", "Crushed by compacting walls, hit by whirling steel blades, wading through lava"),
    ("18d10", "Submerged in lava, hit by a crashing flying fortress"),
    ("24d10", "Tumbling into a vortex of fire on the Plane of Fire; crushed in a moon-sized creature's jaws"),
]

DICE_RE = re.compile(r"^(\d+)d(\d+)$")


def level_band(level: int) -> str:
    if 1 <= level <= 4:
        return "1-4"
    if 5 <= level <= 10:
        return "5-10"
    if 11 <= level <= 16:
        return "11-16"
    if 17 <= level <= 20:
        return "17-20"
    raise ValueError(f"Level {level} out of range (1-20)")


def roll(expr: str) -> int:
    m = DICE_RE.match(expr)
    if not m:
        raise ValueError(f"Bad dice expr: {expr}")
    n, s = int(m.group(1)), int(m.group(2))
    return sum(random.randint(1, s) for _ in range(n))


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--level", type=int, help="Party level (1-20); pairs with --severity")
    g.add_argument("--custom", help="Roll a custom expression like 4d10")
    p.add_argument("--severity", choices=["nuisance", "deadly"], help="Damage severity")
    p.add_argument("--roll", action="store_true", help="Roll the damage, not just show the formula")
    p.add_argument("--seed", type=int, help="Random seed")
    p.add_argument("--json", action="store_true", help="Emit JSON")
    args = p.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    if args.custom:
        expr = args.custom
        avg = None
        rolled = roll(expr) if args.roll else None
        result = {"mode": "custom", "expression": expr, "rolled": rolled}
    else:
        if not args.severity:
            print("Error: --severity is required with --level", file=sys.stderr)
            return 2
        band = level_band(args.level)
        expr, avg = LEVEL_TABLE[band][args.severity]
        rolled = roll(expr) if args.roll else None
        result = {
            "mode": "level",
            "level": args.level,
            "band": band,
            "severity": args.severity,
            "expression": expr,
            "average": avg,
            "rolled": rolled,
        }

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if args.custom:
            print(f"\nDamage: {result['expression']}")
            if rolled is not None:
                print(f"Rolled: {rolled}")
        else:
            print(f"\nLevel {args.level} (band {result['band']}) - {args.severity}")
            print(f"Damage: {result['expression']}  (average {result['average']})")
            if rolled is not None:
                print(f"Rolled: {rolled}")
        if args.severity:
            print("\nImprovising Damage reference (Ch. 2):")
            for expr_i, ex in IMPROV_TABLE:
                print(f"  {expr_i:<7} {ex}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
