#!/usr/bin/env python3
"""Build a balanced D&D 5e (2024) combat encounter.

Procedure (DMG 2024 Ch. 4):
1. Determine XP budget = per-character value × party size, from XP Budget table.
2. Spend the budget on monsters (don't exceed budget; small leftovers fine).
3. Limit to 2-3 stat blocks per encounter for runnability.

Examples:
    python3 encounter.py --level 5 --party 4 --difficulty moderate
    python3 encounter.py -l 3 -p 5 -d high --suggestions 5
    python3 encounter.py -l 8 -p 4 -d low --types Undead,Beast
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path
from typing import Optional

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_json(name: str) -> dict:
    with open(DATA_DIR / name) as f:
        return json.load(f)


def xp_budget(level: int, party: int, difficulty: str) -> int:
    table = load_json("xp_budget.json")["budget"]
    return table[str(level)][difficulty] * party


def filter_monsters(types):
    monsters = load_json("monsters.json")["monsters"]
    if not types:
        return monsters
    types_lower = {t.strip().lower() for t in types}
    return [m for m in monsters if m["type"].lower() in types_lower]


def build_encounter(budget, monsters, rng):
    """Greedy encounter builder: pick monsters that fit remaining budget.
    Mixes one 'anchor' monster (largest that fits) with smaller minions."""
    affordable = [m for m in monsters if m["xp"] <= budget]
    if not affordable:
        return []

    # Pick an anchor: largest that uses 25-60% of budget if possible, else largest fitting
    anchor_candidates = [m for m in affordable if budget * 0.25 <= m["xp"] <= budget * 0.6]
    if not anchor_candidates:
        anchor_candidates = affordable
    anchor = rng.choice(sorted(anchor_candidates, key=lambda m: -m["xp"])[:3])

    encounter = [{"monster": anchor, "count": 1}]
    spent = anchor["xp"]

    # Fill remainder with one type of minion
    remaining = budget - spent
    minion_pool = [m for m in monsters if m["xp"] <= remaining and m["name"] != anchor["name"]]
    if minion_pool:
        # Pick a minion type weighted toward cheaper ones (so more of them)
        minion_pool.sort(key=lambda m: m["xp"])
        minion = rng.choice(minion_pool[: max(5, len(minion_pool) // 2)])
        max_count = remaining // minion["xp"]
        # Cap to reasonable group size
        count = min(int(max_count), 8)
        if count > 0:
            encounter.append({"monster": minion, "count": count})
            spent += minion["xp"] * count

    return encounter


def format_encounter(enc, budget):
    total = sum(e["monster"]["xp"] * e["count"] for e in enc)
    lines = [f"  Total XP: {total} / {budget}  ({100*total//budget if budget else 0}% of budget)"]
    for e in enc:
        m = e["monster"]
        per = m["xp"]
        line_total = per * e["count"]
        lines.append(f"  • {e['count']}× {m['name']:<28} CR {m['cr']:<4} {per:>5} XP each  ({line_total} total)")
    return "\n".join(lines)


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("-l", "--level", type=int, required=True, help="Party level (1-20)")
    p.add_argument("-p", "--party", type=int, required=True, help="Number of player characters")
    p.add_argument("-d", "--difficulty", choices=["low", "moderate", "high"], default="moderate")
    p.add_argument("-s", "--suggestions", type=int, default=3, help="Number of encounter suggestions to generate")
    p.add_argument("-t", "--types", help="Comma-separated creature types to restrict to (e.g. 'Undead,Beast')")
    p.add_argument("--seed", type=int, help="Random seed for reproducibility")
    p.add_argument("--json", action="store_true", help="Emit JSON")
    args = p.parse_args()

    if not 1 <= args.level <= 20:
        print("Error: level must be 1-20", file=sys.stderr)
        return 2
    if args.party < 1:
        print("Error: party size must be >= 1", file=sys.stderr)
        return 2

    rng = random.Random(args.seed)
    budget = xp_budget(args.level, args.party, args.difficulty)
    monster_pool = filter_monsters(args.types.split(",") if args.types else None)

    if not monster_pool:
        print("Error: no monsters match the type filter.", file=sys.stderr)
        return 2

    suggestions = []
    seen = set()
    attempts = 0
    while len(suggestions) < args.suggestions and attempts < args.suggestions * 5:
        attempts += 1
        enc = build_encounter(budget, monster_pool, rng)
        if not enc:
            continue
        key = tuple(sorted((e["monster"]["name"], e["count"]) for e in enc))
        if key in seen:
            continue
        seen.add(key)
        suggestions.append(enc)

    if args.json:
        out = {
            "party_level": args.level,
            "party_size": args.party,
            "difficulty": args.difficulty,
            "xp_budget": budget,
            "suggestions": [
                {
                    "monsters": [{"name": e["monster"]["name"], "cr": e["monster"]["cr"],
                                  "xp_each": e["monster"]["xp"], "count": e["count"]}
                                 for e in enc],
                    "total_xp": sum(e["monster"]["xp"] * e["count"] for e in enc),
                }
                for enc in suggestions
            ],
        }
        print(json.dumps(out, indent=2))
    else:
        print(f"\nLevel {args.level} party of {args.party}, {args.difficulty} difficulty")
        print(f"XP Budget: {budget}  (per char: {budget // args.party})")
        print()
        for i, enc in enumerate(suggestions, 1):
            print(f"Option {i}:")
            print(format_encounter(enc, budget))
            print()
        print("Tip: pick monsters with thematic logic and at most 2-3 distinct stat blocks per fight.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
