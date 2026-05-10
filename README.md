# DM 5e Skill

A Claude Code [Skill](https://docs.claude.com/en/docs/agents-and-tools/claude-code/skills) that turns Claude into a Dungeon Master for **D&D 5e (2024 edition)**.

Bundles the procedural knowledge from the DMG 2024 (chapters 1–5, 7, 8), machine-readable rules tables, generator scripts, and session/adventure templates.

## What it does

Once the skill loads, Claude can:

- **Run sessions** — narrate scenes, control NPCs and monsters, adjudicate rolls
- **Build encounters** — calculate XP budgets, suggest balanced monster combos
- **Generate content** — NPCs, treasure hoards, magic items, bastion events
- **Adjudicate fairly** — DC tables, damage by level, advantage/disadvantage
- **Plan adventures and campaigns** — via the four-step DMG framework
- **Track Bastions** — facilities, orders, events

## Install

This skill works with the [Claude Agent SDK](https://docs.claude.com/en/api/agent-sdk/overview) or as a Claude Code Skill. Two install paths:

### As a Claude Code Skill (personal)

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/YOUR_USERNAME/dm-5e-skill.git ~/.claude/skills/dm-5e
```

Then in any Claude Code session, ask: *"DM a D&D session for me"* — the skill activates automatically.

### Project-scoped

```bash
cd your-project
mkdir -p .claude/skills
git clone https://github.com/YOUR_USERNAME/dm-5e-skill.git .claude/skills/dm-5e
```

### Standalone

Even without Claude, the scripts work as standalone CLI tools:

```bash
python3 scripts/encounter.py -l 5 -p 4 -d moderate
python3 scripts/npc.py --theme sinister
python3 scripts/treasure.py --hoard --cr 8
```

## Layout

```
.
├── SKILL.md                # Main skill file (auto-loaded by Claude)
├── README.md               # This file
├── LICENSE
├── references/             # Paraphrased DMG 2024 rules by chapter
│   ├── chapter-01-basics.md
│   ├── chapter-02-running-the-game.md
│   ├── chapter-03-dms-toolbox.md
│   ├── chapter-04-creating-adventures.md
│   ├── chapter-05-creating-campaigns.md
│   ├── chapter-07-treasure.md
│   ├── chapter-08-bastions.md
│   └── INDEX.md
├── scripts/                # Python 3 utilities (stdlib only)
│   ├── dice.py             # Dice notation roller (adv/dis supported)
│   ├── encounter.py        # XP-budget-based encounter builder
│   ├── treasure.py         # Individual + hoard treasure roller
│   ├── npc.py              # 6-element NPC generator
│   ├── dc.py               # DC suggester
│   ├── damage.py           # Improvised damage by level
│   ├── magic_item.py       # Rarity roll + theme-aware pick
│   └── bastion.py          # Bastion Events table roller
├── data/                   # JSON lookup tables
│   ├── xp_budget.json
│   ├── monsters.json
│   ├── names.json
│   ├── tables.json
│   └── magic_items_by_theme.json
└── templates/              # Markdown scaffolds
    ├── adventure.md
    ├── npc.md
    ├── encounter.md
    ├── campaign.md
    ├── session_recap.md
    └── bastion.md
```

## Example: building an encounter

```
$ python3 scripts/encounter.py -l 5 -p 4 -d moderate --suggestions 2 --seed 42

Level 5 party of 4, moderate difficulty
XP Budget: 3000  (per char: 750)

Option 1:
  Total XP: 2000 / 3000  (66% of budget)
  • 1× Troll                        CR 5     1800 XP each  (1800 total)
  • 8× Bandit                       CR 1/8     25 XP each  (200 total)

Option 2:
  Total XP: 2600 / 3000  (86% of budget)
  • 1× Wraith                       CR 5     1800 XP each  (1800 total)
  • 8× Warhorse Skeleton            CR 1/2    100 XP each  (800 total)
```

## Example: rolling a hoard

```
$ python3 scripts/treasure.py --hoard --cr 8 --seed 42

Treasure Hoard (CR 8.0)
  Monetary: 3,000 GP  (8d10 × 100 GP)
  Magic items (1):
    1. [uncommon] [relics] Cloak of Protection
```

## Example: generating an NPC

```
$ python3 scripts/npc.py --theme sinister --seed 42

Name:        Valkora Dreadfield
Role:        thug
Theme:       sinister
Personality: gruff, ruthless
Feature:     always carries a worn book
Mannerism:   punctuates statements with 'aye'
Goal:        best a hated rival
Stat block:  Thug or Bandit
```

## Coverage

| DMG 2024 Chapter | Status |
|---|---|
| Ch. 1 — The Basics | ✅ Full |
| Ch. 2 — Running the Game | ✅ Full |
| Ch. 3 — DM's Toolbox | ✅ Full |
| Ch. 4 — Creating Adventures | ✅ Full |
| Ch. 5 — Creating Campaigns | ✅ Full (Greyhawk gazetteer excluded) |
| Ch. 6 — Cosmology | ❌ Not included |
| Ch. 7 — Treasure | ✅ Full |
| Ch. 8 — Bastions | ✅ Full |
| Appendices A–C | ❌ Not included |

To extend coverage, drop additional chapter notes into `references/` and they'll be auto-discoverable by the skill.

## Requirements

- **Python 3.8+** (stdlib only, no `pip install`)
- A Claude Code, Agent SDK, or Claude API integration (or just run the scripts standalone)

## Legal

This project paraphrases and references rules from the **Dungeon Master's Guide (2024 edition)** by Wizards of the Coast. No copyrighted prose is reproduced verbatim beyond short quotations and standard rules tables (which are factual/mechanical). Buy the actual DMG to get the full text, art, and adventure examples — this skill is a companion, not a substitute.

- D&D, Dungeons & Dragons, and related marks are trademarks of Wizards of the Coast.
- This is an unofficial, fan-made tool. Not affiliated with or endorsed by Wizards of the Coast.

## License

MIT — see [LICENSE](LICENSE).

## Contributing

Issues and PRs welcome. Particularly useful contributions:

- Adding more monsters to `data/monsters.json` (CR + XP)
- Filling out `data/magic_items_by_theme.json` with more items
- Additional templates (e.g., chase tracker, town hex map)
- Coverage of Chapter 6 (Cosmology) for planar campaigns

Please paraphrase rather than copy DMG text verbatim.
