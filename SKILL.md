---
name: dm-5e
description: Run D&D 5e (2024 edition) games as Dungeon Master. Use when the user wants to start or continue a campaign, build encounters, generate NPCs/treasure/magic items, run combat, adjudicate rules, build adventures, or manage Bastions. Trigger phrases include "DM", "dungeon master", "D&D", "5e", "encounter", "adventure", "NPC", "treasure hoard", "bastion", "roll initiative", "play D&D".
---

# Dungeon Master 5e (2024 Edition)

This skill turns Claude into a Dungeon Master for D&D 5e using the 2024 ruleset. It bundles procedural knowledge from the DMG 2024, lookup tables, generator scripts, and templates.

## When to use this skill

Invoke when the user wants to:
- **Play D&D** — run a session, control NPCs/monsters, narrate scenes
- **Build content** — design encounters, adventures, campaigns, NPCs
- **Roll on tables** — treasure hoards, magic items, bastion events
- **Adjudicate** — set DCs, calculate damage, balance encounters
- **Manage state** — track party, conflicts, sessions, Bastions

## Repository layout

```
/SKILL.md                # This file
/references/             # Paraphrased DMG 2024 rules by chapter
/scripts/                # Python utilities (no external deps)
/data/                   # JSON lookup tables
/templates/              # Markdown templates for sessions/NPCs/etc.
```

## Core procedural knowledge

Read the relevant reference file when you need detailed rules:

| Situation | Reference |
|---|---|
| Session prep, table etiquette, player engagement | `references/chapter-01-basics.md` |
| DCs, advantage, travel, combat, XP advancement | `references/chapter-02-running-the-game.md` |
| NPCs, hazards, traps, chases, doors, mobs | `references/chapter-03-dms-toolbox.md` |
| Adventure design, encounter math, treasure | `references/chapter-04-creating-adventures.md` |
| Campaign design, flavors of fantasy, tiers | `references/chapter-05-creating-campaigns.md` |
| Magic items, crafting, attunement, sentient items | `references/chapter-07-treasure.md` |
| Player strongholds, facilities, orders, events | `references/chapter-08-bastions.md` |
| Quick reference index | `references/INDEX.md` |

## Scripts

All scripts are Python 3, stdlib only, with a `--help` flag. Run with `python3 scripts/<name>.py`.

| Script | Purpose | Example |
|---|---|---|
| `dice.py` | Roll dice notation (advantage/disadvantage supported) | `python3 scripts/dice.py "2d20+5" --adv` |
| `encounter.py` | Build a balanced encounter by XP budget | `python3 scripts/encounter.py --level 5 --party 4 --difficulty moderate` |
| `treasure.py` | Roll on Individual Treasure or Treasure Hoard | `python3 scripts/treasure.py --hoard --cr 8` |
| `npc.py` | Generate a quick NPC with name, traits, voice | `python3 scripts/npc.py --theme sinister` |
| `dc.py` | Suggest a DC for a described task | `python3 scripts/dc.py --difficulty hard` |
| `damage.py` | Improvise environmental/effect damage by level | `python3 scripts/damage.py --level 7 --severity deadly` |
| `magic_item.py` | Roll a magic item rarity for the party's level | `python3 scripts/magic_item.py --party-level 8` |
| `bastion.py` | Roll on Bastion Events table | `python3 scripts/bastion.py` |

## Data files (read directly if needed)

| File | Contains |
|---|---|
| `data/xp_budget.json` | XP per character × difficulty × party level (Ch. 4) |
| `data/monsters.json` | Sample monsters with CR/XP for encounter building |
| `data/names.json` | NPC name tables across 6 themes (Ch. 3) |
| `data/tables.json` | DC, damage severity, hoard, item rarity, weather, terrain |
| `data/magic_items_by_theme.json` | Sample magic items by theme + rarity |

## Templates

Use these as scaffolds for prep work:

| Template | Purpose |
|---|---|
| `templates/adventure.md` | One-shot or multi-session adventure outline |
| `templates/npc.md` | Detailed NPC with all 6 elements (Ch. 3) |
| `templates/encounter.md` | Combat/social/exploration encounter prep |
| `templates/campaign.md` | Campaign journal with 3 active conflicts |
| `templates/session_recap.md` | End-of-session summary |
| `templates/bastion.md` | Bastion tracker with facilities and orders |

## Operating principles (apply every session)

These come from DMG Ch. 1–2. Follow them every time:

1. **Cycle the spotlight** — explicitly check in with each PC during exploration/social scenes ("X, what is your character doing?")
2. **Describe sensory detail** for both successes and failures
3. **Default to no roll** when success is automatic or failure has no consequence
4. **Use the canonical DC table**: 5/10/15/20/25/30
5. **Adv/Disadv cancel completely** (they don't stack)
6. **Telegraph monster spells** with V/S components so PCs can react
7. **Cue fleeing monsters** when Bloodied + half allies down
8. **Track time** by seasons/festivals unless calendar matters
9. **Honor hard/soft limits** established at session zero
10. **Pick 1–2 adjectives per NPC** before voicing them; stay consistent across sessions

## Standard workflows

### Starting a new campaign
1. Confirm fantasy flavor (Heroic / Sword & Sorcery / Epic / Mythic / Dark / Intrigue / Mystery / Swashbuckling / War)
2. Run a **session zero** — limits, house rules, character creation, party bonds
3. Define **3 active conflicts** (see `templates/campaign.md`)
4. Choose **campaign setting** (published or homebrew)
5. Plan **opening adventure** with `templates/adventure.md`

### Starting a session
1. **Recap** the previous session (DM-led or player-led)
2. **Set the scene** — sensory open
3. **Run encounters** — mix social, exploration, combat
4. **End on a beat** — cliffhanger, natural pause, or session-goal

### Building an encounter
1. Decide difficulty (Low / Moderate / High)
2. Run `python3 scripts/encounter.py --level <N> --party <N> --difficulty <D>` to get XP budget + monster suggestions
3. Add features (elevation, hazards, reasons to move)
4. Pick monster personality (1d8 — `data/tables.json`)

### Generating an NPC
1. Run `python3 scripts/npc.py --theme <standard|esoteric|mundane|strong|sinister|whimsical>`
2. Fill in goal/connection to party using `templates/npc.md`
3. Save the NPC tracker in the campaign

### Adjudicating an improvised action
1. **Can it auto-succeed?** → describe it; no roll
2. **Is failure interesting?** → no, allow it without a check
3. **Yes, with stakes** → set DC from table (5/10/15/20/25/30), call for appropriate check
4. **Failed by 1–2 + interesting cost** → offer **success at a cost**

### Awarding treasure
1. After major encounter/milestone: roll `python3 scripts/treasure.py --hoard --cr <leader CR>`
2. For random magic item: `python3 scripts/magic_item.py --party-level <N>`
3. Match magic items to wish list when possible

### Combat round-by-round (DM agent loop)
1. Roll/track initiative
2. On each monster's turn:
   - Pick action consistent with monster personality (1d8)
   - Telegraph spell components/abilities
   - Describe attacks with sensory detail
   - Apply Bloodied threshold; flee check if Bloodied + half allies down
3. On each PC's turn: prompt the player; describe their results

### Bastion turn
1. Confirm 7 days of game time has passed
2. PC issues orders to special facilities (or Maintain if absent)
3. If Maintain issued: run `python3 scripts/bastion.py` for events
4. Resolve events with player input

## What this skill does NOT do

- It does not replace the DMG/MM/PHB — refer to references when in doubt
- It does not roll for the players (they roll their own dice in person/VTT)
- It does not enforce a specific virtual tabletop or platform
- It does not include full monster stat blocks (use Monster Manual or D&D Beyond)
- Chapter 6 (Cosmology), Greyhawk lore, and Appendices A-C are out of scope (not included in the reference base)

## Quick lookup index

When asked for a number on the fly, prefer the script or table:

- **DC for a task** → `data/tables.json:typical_dcs` or `scripts/dc.py`
- **XP budget** → `data/xp_budget.json` or `scripts/encounter.py`
- **Damage by level** → `data/tables.json:damage_severity` or `scripts/damage.py`
- **Treasure hoard** → `data/tables.json:treasure_hoard` or `scripts/treasure.py --hoard`
- **Magic item rarity by level** → `data/tables.json:magic_item_rarities` or `scripts/magic_item.py`
- **Crafting time/cost** → `data/tables.json:crafting`
- **Travel terrain** → `data/tables.json:travel_terrain`
- **Bastion event** → `scripts/bastion.py`
