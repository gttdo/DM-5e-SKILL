#!/usr/bin/env python3
"""Roll on the Bastion Events table (DMG 2024 Ch. 8).

Triggered when a PC issues the Maintain order to their Bastion
(or by default when the PC isn't present and 7+ days have passed).

Examples:
    python3 bastion.py
    python3 bastion.py --count 4   # roll 4 events
    python3 bastion.py --json
"""

import argparse
import json
import random
import sys

EVENTS = [
    {"roll": (1, 50),   "event": "All Is Well",
     "details": "Nothing significant happens. Roll 1d8 for flavor (see all_is_well_1d8 in tables.json)."},
    {"roll": (51, 55),  "event": "Attack",
     "details": "The Bastion is attacked. Defenders + hirelings face the assault. The owner may need to respond."},
    {"roll": (56, 58),  "event": "Criminal Hireling",
     "details": "A hireling is revealed to be a criminal. PC decides how to handle them."},
    {"roll": (59, 63),  "event": "Extraordinary Opportunity",
     "details": "Bastion can host a festival/research/noble's audience. Cost: 500 GP to seize the opportunity; reroll on this table (no recursion). Decline: no cost, no benefit."},
    {"roll": (64, 72),  "event": "Friendly Visitors",
     "details": "Visitors want brief use of a special facility. They pay 1d6 × 100 GP."},
    {"roll": (73, 76),  "event": "Guest",
     "details": "An NPC arrives as a guest. RP opportunity; may bring information or complications."},
    {"roll": (77, 79),  "event": "Lost Hirelings",
     "details": "Some hirelings vanish. They may need rescue or replacement."},
    {"roll": (80, 83),  "event": "Magical Discovery",
     "details": "A magical phenomenon manifests in the Bastion — item, portal, or supernatural event."},
    {"roll": (84, 91),  "event": "Refugees",
     "details": "A group of refugees seeks shelter. RP opportunity; may shift local reputation."},
    {"roll": (92, 98),  "event": "Request for Aid",
     "details": "Local request — protect a caravan, defend a friend, etc. May seed a side adventure."},
    {"roll": (99, 100), "event": "Treasure",
     "details": "The Bastion gains treasure (hireling found something valuable, NPC dropped off a chest)."},
]

ALL_IS_WELL = [
    "Accident reports are way down.",
    "The leak in the roof has been fixed.",
    "No vermin infestations to report.",
    "You-Know-Who lost their spectacles again.",
    "One of your hirelings adopted a stray dog.",
    "You received a lovely letter from a friend.",
    "Some practical joker has been putting rotten eggs in people's boots.",
    "Someone thought they saw a ghost.",
]


def roll_event() -> dict:
    n = random.randint(1, 100)
    for e in EVENTS:
        lo, hi = e["roll"]
        if lo <= n <= hi:
            result = {"d100": n, "event": e["event"], "details": e["details"]}
            if e["event"] == "All Is Well":
                d8 = random.randint(1, 8)
                result["flavor"] = ALL_IS_WELL[d8 - 1]
                result["d8"] = d8
            elif e["event"] == "Friendly Visitors":
                payment = random.randint(1, 6) * 100
                result["payment_gp"] = payment
            return result
    raise RuntimeError("Roll out of bounds (impossible)")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--count", type=int, default=1, help="Number of events to roll")
    p.add_argument("--seed", type=int, help="Random seed")
    p.add_argument("--json", action="store_true", help="Emit JSON")
    args = p.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    results = [roll_event() for _ in range(max(1, args.count))]

    if args.json:
        print(json.dumps(results if len(results) > 1 else results[0], indent=2))
        return 0

    for i, r in enumerate(results, 1):
        if len(results) > 1:
            print(f"\n--- Bastion Turn {i} (d100 = {r['d100']}) ---")
        else:
            print(f"\nd100 = {r['d100']}")
        print(f"Event: {r['event']}")
        print(f"Details: {r['details']}")
        if "flavor" in r:
            print(f"Flavor (d8 = {r['d8']}): {r['flavor']}")
        if "payment_gp" in r:
            print(f"Visitor payment: {r['payment_gp']} GP")
    return 0


if __name__ == "__main__":
    sys.exit(main())
