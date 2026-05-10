#!/usr/bin/env python3
"""Generate a quick NPC for D&D 5e (2024).

Produces the six elements from DMG Ch. 3:
  Name, Appearance, Personality, Stat Block recommendation, Mannerisms, Goal.

Examples:
    python3 npc.py
    python3 npc.py --theme sinister
    python3 npc.py --theme whimsical --count 3
    python3 npc.py --theme standard --json
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# A loose mapping from NPC role hint to a recommended Monster Manual stat block.
STAT_BLOCK_HINTS = {
    "guard":        "Guard or Veteran",
    "soldier":      "Veteran or Knight",
    "thug":         "Thug or Bandit",
    "spy":          "Spy or Assassin",
    "noble":        "Noble or Knight",
    "merchant":     "Commoner (or Noble if wealthy)",
    "priest":       "Priest or Acolyte",
    "scholar":      "Acolyte or Mage (lower-CR)",
    "mage":         "Mage or Archmage",
    "rogue":        "Bandit, Spy, or Assassin",
    "innkeeper":    "Commoner",
    "captain":      "Bandit Captain or Knight",
    "elder":        "Priest or Commoner",
    "artisan":      "Commoner",
    "outlaw":       "Bandit, Berserker, or Bandit Captain",
}


def load_names() -> dict:
    with open(DATA_DIR / "names.json") as f:
        return json.load(f)


def pick(rng: random.Random, seq):
    return rng.choice(seq)


def generate_npc(rng: random.Random, theme: str, names: dict, role: str | None = None) -> dict:
    if theme not in names["themes"]:
        raise ValueError(f"Unknown theme: {theme}")
    n = names["themes"][theme]
    given = pick(rng, n["given"])
    surname = pick(rng, n["surname"])

    personality = sorted(rng.sample(names["personality_adjectives"], 2))
    feature = pick(rng, names["distinctive_features"])
    mannerism = pick(rng, names["mannerisms"])
    goal = pick(rng, names["goals"])

    if role is None:
        role = pick(rng, list(STAT_BLOCK_HINTS.keys()))
    stat_block = STAT_BLOCK_HINTS.get(role, "Commoner (adapt as needed)")

    return {
        "name": f"{given} {surname}",
        "theme": theme,
        "role": role,
        "personality_adjectives": personality,
        "distinctive_feature": feature,
        "mannerism": mannerism,
        "goal": goal,
        "stat_block_suggestion": stat_block,
    }


def format_npc(npc: dict) -> str:
    return "\n".join([
        f"Name:        {npc['name']}",
        f"Role:        {npc['role']}",
        f"Theme:       {npc['theme']}",
        f"Personality: {', '.join(npc['personality_adjectives'])}",
        f"Feature:     {npc['distinctive_feature']}",
        f"Mannerism:   {npc['mannerism']}",
        f"Goal:        {npc['goal']}",
        f"Stat block:  {npc['stat_block_suggestion']}",
    ])


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--theme", choices=["standard", "esoteric", "mundane", "strong", "sinister", "whimsical"],
                   default="standard", help="Name theme")
    p.add_argument("--role", choices=sorted(STAT_BLOCK_HINTS.keys()), default=None,
                   help="Role hint (drives stat block suggestion)")
    p.add_argument("--count", type=int, default=1, help="Number of NPCs to generate")
    p.add_argument("--seed", type=int, help="Random seed")
    p.add_argument("--json", action="store_true", help="Emit JSON")
    args = p.parse_args()

    rng = random.Random(args.seed)
    names = load_names()
    npcs = [generate_npc(rng, args.theme, names, args.role) for _ in range(max(1, args.count))]

    if args.json:
        print(json.dumps(npcs if len(npcs) > 1 else npcs[0], indent=2))
        return 0

    for i, npc in enumerate(npcs):
        if i:
            print()
            print("-" * 40)
            print()
        print(format_npc(npc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
