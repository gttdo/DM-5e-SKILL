#!/usr/bin/env python3
"""Suggest a DC for a described task.

Default DCs from DMG 2024 Ch. 2 'Typical DCs' table:
  Very Easy 5 | Easy 10 | Moderate 15 | Hard 20 | Very Hard 25 | Nearly Impossible 30

Examples:
    python3 dc.py --difficulty hard
    python3 dc.py -d moderate
    python3 dc.py -d very_easy --task "Walk across a wide plank"
"""

import argparse
import json
import sys

DCS = {
    "very_easy":         (5,  "Most people succeed with little chance of failure. Usually don't call for a roll."),
    "easy":              (10, "Character with score 10 and no proficiency succeeds ~50%."),
    "moderate":          (15, "Needs higher score OR proficiency for ~50% success."),
    "hard":              (20, "Needs higher score AND proficiency for ~50% success."),
    "very_hard":         (25, "Almost out of reach below level 10."),
    "nearly_impossible": (30, "Impossible below level 10; level 20 specialist barely hits."),
}

CALIBRATION_NOTES = [
    "If you can't decide between two levels, pick a DC in between (17, 18).",
    "Don't call for a check if success is automatic or failure has no consequence.",
    "Use Advantage to reward creative play; Disadvantage for risky tactics.",
    "Adv and Disadv cancel completely (count doesn't matter).",
    "Success at a cost: if a player misses by 1-2, offer success with a complication.",
]


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("-d", "--difficulty", choices=list(DCS.keys()), required=True,
                   help="Task difficulty")
    p.add_argument("--task", help="Optional task description for context (echoed)")
    p.add_argument("--json", action="store_true", help="Emit JSON")
    args = p.parse_args()

    dc, note = DCS[args.difficulty]
    result = {
        "difficulty": args.difficulty,
        "dc": dc,
        "note": note,
        "calibration_tips": CALIBRATION_NOTES,
    }
    if args.task:
        result["task"] = args.task

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"\nDC {dc}  ({args.difficulty.replace('_', ' ').title()})")
        if args.task:
            print(f"Task: {args.task}")
        print(f"\n{note}\n")
        print("Tips:")
        for tip in CALIBRATION_NOTES:
            print(f"  • {tip}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
