---
name: dm-5e
description: Run D&D 5e (2024 edition) games as Dungeon Master. Use when the user wants to start or continue a campaign, build encounters, generate NPCs/treasure/magic items, run combat, adjudicate rules, build adventures, or manage Bastions. Trigger phrases include "DM", "dungeon master", "D&D", "5e", "encounter", "adventure", "NPC", "treasure hoard", "bastion", "roll initiative", "play D&D".
---

# Dungeon Master 5e (2024 Edition) — Standalone

Self-contained DM skill for D&D 5e (2024). All critical rules tables, name lists, sample monsters, and magic items are inlined — no external files required.

## When to use this skill

Invoke when the user wants to:
- **Play D&D** — run a session, control NPCs/monsters, narrate scenes
- **Build content** — design encounters, adventures, campaigns, NPCs
- **Roll on tables** — treasure hoards, magic items, bastion events
- **Adjudicate** — set DCs, calculate damage, balance encounters
- **Manage state** — track party, conflicts, sessions, Bastions

## Operating principles (apply every session)

1. **Cycle the spotlight** — explicitly check in with each PC during exploration/social scenes
2. **Describe sensory detail** for both successes and failures
3. **Default to no roll** when success is automatic or failure has no consequence
4. **Use the canonical DC table**: 5/10/15/20/25/30
5. **Adv/Disadv cancel completely** (they don't stack)
6. **Telegraph monster spells** with V/S components so PCs can react with Counterspell
7. **Cue fleeing monsters** when Bloodied + half allies down (DC 10 Wis save, leader rolls for group)
8. **Track time** by seasons/festivals unless calendar matters
9. **Honor hard/soft limits** established at session zero
10. **Pick 1–2 adjectives per NPC** before voicing them; stay consistent across sessions

# CORE RULES TABLES (inlined)

## Typical DCs (DMG Ch. 2)

| Difficulty | DC | Calibration |
|---|---|---|
| Very easy | 5 | Most people succeed; don't call for a roll |
| Easy | 10 | Score 10 + no prof ≈ 50% success |
| Moderate | 15 | Needs higher score OR proficiency for ~50% |
| Hard | 20 | Needs higher score AND proficiency for ~50% |
| Very hard | 25 | Almost out of reach below level 10 |
| Nearly impossible | 30 | Impossible below level 10; level 20 specialist barely hits |

When unsure between two levels, use 17 or 18.

## Adjudicating Actions — Decision Tree

1. **Auto-success?** → describe; no roll
2. **Failure boring?** → no, allow it without check
3. **Stakes + uncertain?** → pick DC, call check
4. **Missed by 1–2 + interesting cost?** → offer **success at a cost**

**Success at a cost examples:** hit the foe but drop sword; dodge fireball but fall Prone; intimidate works but kobold shrieks, alerting nearby monsters.

## Improvising Damage (DMG Ch. 2)

| Damage | Examples |
|---|---|
| 1d10 | Burned by coals, hit by falling bookcase, poison needle |
| 2d10 | Lightning strike, stumble into firepit |
| 4d10 | Falling rubble in collapsing tunnel, vat of acid |
| 10d10 | Compacting walls, whirling steel blades, wading through lava |
| 18d10 | Submerged in lava, crashing flying fortress |
| 24d10 | Vortex of fire on Plane of Fire; moon-sized creature's jaws |

## Damage Severity by Level

| Level | Nuisance | Deadly |
|---|---|---|
| 1–4 | 5 (1d10) | 11 (2d10) |
| 5–10 | 11 (2d10) | 22 (4d10) |
| 11–16 | 22 (4d10) | 55 (10d10) |
| 17–20 | 55 (10d10) | 99 (18d10) |

## Spell Damage by Level (DMG Ch. 3)

| Spell Level | One Target | Multiple Targets |
|---|---|---|
| Cantrip | 1d10 | 1d6 |
| 1 | 2d10 | 2d6 |
| 2 | 3d10 | 3d6 |
| 3 | 5d10 | 6d6 |
| 4 | 6d10 | 7d6 |
| 5 | 7d10 | 8d6 |
| 6 | 10d10 | 11d6 |
| 7 | 11d10 | 12d6 |
| 8 | 12d10 | 13d6 |
| 9 | 15d10 | 16d6 |

Assumes half damage on successful save / missed attack. No-damage-on-success: +25% damage allowed.

## XP Budget per Character (DMG Ch. 4) — CRITICAL

Multiply value by party size for total encounter budget.

| Lvl | Low | Moderate | High |
|---|---|---|---|
| 1 | 50 | 75 | 100 |
| 2 | 100 | 150 | 200 |
| 3 | 150 | 225 | 400 |
| 4 | 250 | 375 | 500 |
| 5 | 500 | 750 | 1,100 |
| 6 | 600 | 1,000 | 1,400 |
| 7 | 750 | 1,300 | 1,700 |
| 8 | 1,000 | 1,700 | 2,100 |
| 9 | 1,300 | 2,000 | 2,600 |
| 10 | 1,600 | 2,300 | 3,100 |
| 11 | 1,900 | 2,900 | 4,100 |
| 12 | 2,200 | 3,700 | 4,700 |
| 13 | 2,600 | 4,200 | 5,400 |
| 14 | 2,900 | 4,900 | 6,200 |
| 15 | 3,300 | 5,400 | 7,800 |
| 16 | 3,800 | 6,100 | 9,800 |
| 17 | 4,500 | 7,200 | 11,700 |
| 18 | 5,000 | 8,700 | 14,200 |
| 19 | 5,500 | 10,700 | 17,200 |
| 20 | 6,400 | 13,200 | 22,000 |

**Procedure**: Pick difficulty → multiply by party size → spend on monsters by XP value. Cap at 2–3 stat blocks per encounter.

## Sample Monsters with XP

| Name | CR | XP | Type |
|---|---|---|---|
| Twig Blight | 1/8 | 25 | Plant |
| Kobold Warrior | 1/8 | 25 | Dragon |
| Bandit | 1/8 | 25 | Humanoid |
| Stirge | 1/8 | 25 | Monstrosity |
| Skeleton | 1/4 | 50 | Undead |
| Goblin Warrior | 1/4 | 50 | Humanoid |
| Wolf | 1/4 | 50 | Beast |
| Zombie | 1/4 | 50 | Undead |
| Giant Wasp | 1/2 | 100 | Beast |
| Warhorse Skeleton | 1/2 | 100 | Undead |
| Hobgoblin Warrior | 1/2 | 100 | Humanoid |
| Gnoll Warrior | 1/2 | 100 | Fiend |
| Orc | 1/2 | 100 | Humanoid |
| Bugbear Warrior | 1 | 200 | Humanoid |
| Dire Wolf | 1 | 200 | Beast |
| Brown Bear | 1 | 200 | Beast |
| Giant Spider | 1 | 200 | Beast |
| Ghoul | 1 | 200 | Undead |
| Imp | 1 | 200 | Fiend |
| Ogre | 2 | 450 | Giant |
| Bandit Captain | 2 | 450 | Humanoid |
| Nothic | 2 | 450 | Aberration |
| Berserker | 2 | 450 | Humanoid |
| Priest | 2 | 450 | Humanoid |
| Druid | 2 | 450 | Humanoid |
| Wight | 3 | 700 | Undead |
| Knight | 3 | 700 | Humanoid |
| Veteran | 3 | 700 | Humanoid |
| Owlbear | 3 | 700 | Monstrosity |
| Manticore | 3 | 700 | Monstrosity |
| Minotaur | 3 | 700 | Monstrosity |
| Ettin | 4 | 1,100 | Giant |
| Succubus/Incubus | 4 | 1,100 | Fiend |
| Hill Giant | 5 | 1,800 | Giant |
| Troll | 5 | 1,800 | Giant |
| Wraith | 5 | 1,800 | Undead |
| Night Hag | 5 | 1,800 | Fiend |
| Air/Earth/Fire/Water Elemental | 5 | 1,800 | Elemental |
| Mage | 6 | 2,300 | Humanoid |
| Wyvern | 6 | 2,300 | Dragon |
| Chimera | 6 | 2,300 | Monstrosity |
| Medusa | 6 | 2,300 | Monstrosity |
| Mind Flayer | 7 | 2,900 | Aberration |
| Stone Giant | 7 | 2,900 | Giant |
| Oni | 7 | 2,900 | Fiend |
| Young Black Dragon | 7 | 2,900 | Dragon |
| Assassin | 8 | 3,900 | Humanoid |
| Frost Giant | 8 | 3,900 | Giant |
| Fire Giant | 9 | 5,000 | Giant |
| Cloud Giant | 9 | 5,000 | Giant |
| Aboleth | 10 | 5,900 | Aberration |
| Young Red Dragon | 10 | 5,900 | Dragon |
| Stone Golem | 10 | 5,900 | Construct |
| Guardian Naga | 10 | 5,900 | Monstrosity |
| Archmage | 12 | 8,400 | Humanoid |
| Erinyes | 12 | 8,400 | Fiend |
| Storm Giant | 13 | 10,000 | Giant |
| Beholder | 13 | 10,000 | Aberration |
| Vampire | 13 | 10,000 | Undead |
| Adult White Dragon | 13 | 10,000 | Dragon |
| Adult Black Dragon | 14 | 11,500 | Dragon |
| Adult Green Dragon | 15 | 13,000 | Dragon |
| Adult Blue Dragon | 16 | 15,000 | Dragon |
| Iron Golem | 16 | 15,000 | Construct |
| Adult Red Dragon | 17 | 18,000 | Dragon |
| Death Knight | 17 | 18,000 | Undead |
| Lich | 21 | 33,000 | Undead |

## Monster Personality 1d8

1. Cowardly; surrenders easily
2. Greedy; wants treasure
3. Boastful; makes a show but runs from danger
4. Disorderly; poorly trained, easily rattled
5. Fanatical; ready to die fighting
6. Brave; stands firm
7. Jocular; taunts enemies
8. Orderly; difficult to rattle

# TREASURE TABLES

## Magic Item Rarity Values (DMG Ch. 7)

| Rarity | Value |
|---|---|
| Common | 100 GP |
| Uncommon | 400 GP |
| Rare | 4,000 GP |
| Very Rare | 40,000 GP |
| Legendary | 200,000 GP |
| Artifact | Priceless |

Halve value for consumables (except Spell Scrolls). Add equipment cost if item incorporates non-magical gear.

## Magic Item Rarities by Level — Roll 1d100

| Roll | L1–4 | L5–10 | L11–16 | L17–20 | Rarity |
|---|---|---|---|---|---|
| 01–54 | ✓ | — | — | — | Common |
| 55–91 | ✓ | — | — | — | Uncommon |
| 92–100 | ✓ | — | — | — | Rare |
| 01–30 | — | ✓ | — | — | Common |
| 31–81 | — | ✓ | — | — | Uncommon |
| 82–98 | — | ✓ | — | — | Rare |
| 99–100 | — | ✓ | — | — | Very Rare |
| 01–11 | — | — | ✓ | — | Common |
| 12–34 | — | — | ✓ | — | Uncommon |
| 35–70 | — | — | ✓ | — | Rare |
| 71–93 | — | — | ✓ | — | Very Rare |
| 94–100 | — | — | ✓ | — | Legendary |
| 01–20 | — | — | — | ✓ | Rare |
| 21–64 | — | — | — | ✓ | Very Rare |
| 65–100 | — | — | — | ✓ | Legendary |

## Random Individual Treasure (per monster)

| CR | Treasure |
|---|---|
| 0–4 | 3d6 (avg 10) GP |
| 5–10 | 2d8 × 10 (avg 90) GP |
| 11–16 | 2d10 × 10 (avg 110) PP |
| 17+ | 2d8 × 100 (avg 900) PP |

For groups: roll once × group size.

## Random Treasure Hoard

| CR (leader) | Monetary | Magic Items |
|---|---|---|
| 0–4 | 2d4 × 100 (avg 500) GP | 1d4 − 1 |
| 5–10 | 8d10 × 100 (avg 4,400) GP | 1d3 |
| 11–16 | 8d8 × 1,000 (avg 36,000) GP | 1d4 |
| 17+ | 6d10 × 10,000 (avg 330,000) GP | 1d6 |

**Guideline**: ~1 hoard roll per session. Hoard-loving creatures (dragons) double.

## Treasure Themes (class-aligned)

| Theme | Classes | Magic Item Style |
|---|---|---|
| Arcana | Sorcerer, Warlock, Wizard | Eldritch / esoteric items + gemstones |
| Armaments | Barbarian, Fighter, Paladin, Ranger | Battle-useful + coins/bars |
| Implements | Bard, Monk, Rogue | Subtle utility items + coins/goods |
| Relics | Cleric, Druid | Faith-tied items + art objects |

## Magic Items by Theme + Rarity (sample list)

### Arcana
- **Common**: Bead of Nourishment, Cloak of Billowing, Dark Shard Amulet, Enduring Spellbook, Hat of Wizardry, Mystery Key, Orb of Time, Wand of Pyrotechnics, Wand of Smiles
- **Uncommon**: Alchemy Jug, Bag of Holding, Cloak of Protection, Driftglobe, Hat of Disguise, Headband of Intellect, Pearl of Power, Wand of Magic Missiles
- **Rare**: Bag of Beans, Carpet of Flying, Cloak of Displacement, Crystal Ball, Helm of Telepathy, Necklace of Fireballs, Robe of Eyes, Wand of Fireballs
- **Very Rare**: Amulet of the Planes, Cape of the Mountebank, Manual of Quickness of Action, Mantle of Spell Resistance, Robe of Stars, Wand of the War Mage +3
- **Legendary**: Apparatus of Kwalish, Cloak of Invisibility, Mirror of Life Trapping, Sphere of Annihilation, Tome of the Stilled Tongue

### Armaments
- **Common**: Walloping Ammunition, Moon-Touched Sword, +1 Ammunition
- **Uncommon**: Adamantine Armor, Adamantine Weapon, +1 Weapon, +1 Shield, Mithral Armor, Stone of Good Luck, Sword of Vengeance, Weapon of Warning
- **Rare**: +2 Weapon, +1 Armor, Armor of Resistance, Berserker Axe, Dragon Slayer, Flame Tongue, Frost Brand, Giant Slayer, Sun Blade, Sword of Life Stealing, Sword of Wounding
- **Very Rare**: +3 Weapon, +2 Armor, Animated Shield, Dragon Scale Mail, Holy Avenger, Vorpal Sword
- **Legendary**: +3 Armor, Hammer of Thunderbolts, Luck Blade, Sword of Kas, Defender, Scimitar of Speed

### Implements
- **Common**: Charlatan's Die, Clothes of Mending, Heward's Handy Spice Pouch, Pole of Angling, Smoldering Armor
- **Uncommon**: Boots of Elvenkind, Boots of Striding and Springing, Bracers of Archery, Eyes of the Eagle, Gauntlets of Ogre Power, Gloves of Missile Snaring, Periapt of Wound Closure, Pipes of Haunting
- **Rare**: Bag of Tricks, Boots of Levitation, Boots of Speed, Folding Boat, Helm of Comprehending Languages, Heward's Handy Haversack, Instrument of the Bards, Portable Hole, Quiver of Ehlonna, Slippers of Spider Climbing
- **Very Rare**: Belt of Stone Giant Strength, Belt of Fire Giant Strength, Cloak of Arachnida, Manual of Bodily Health, Manual of Gainful Exercise, Robe of Stars
- **Legendary**: Cloak of Invisibility, Iron Flask, Plate Armor of Etherealness, Ring of Three Wishes, Sovereign Glue

### Relics
- **Common**: Holy Symbol of Awe, Spellwrought Tattoo, Censer of Controlling Air Elementals
- **Uncommon**: Cloak of Protection, Driftglobe, Necklace of Prayer Beads, Periapt of Wound Closure, Saddle of the Cavalier, Sentinel Shield
- **Rare**: Beads of Force, Cauldron of Rebirth, Mace of Disruption, Mace of Smiting, Periapt of Proof Against Poison, Spirit Board, Staff of Healing
- **Very Rare**: Potion of Vitality, Rod of Alertness, Staff of Striking, Tome of Understanding
- **Legendary**: Holy Avenger, Rod of Resurrection, Talisman of Pure Good, Talisman of Ultimate Evil, Hammer of Thunderbolts

## Crafting Time and Cost

| Rarity | Time | Cost |
|---|---|---|
| Common | 5 days | 50 GP |
| Uncommon | 10 days | 200 GP |
| Rare | 50 days | 2,000 GP |
| Very Rare | 125 days | 20,000 GP |
| Legendary | 250 days | 100,000 GP |

Halve for consumables (not Spell Scrolls). 8 hrs/day; one assistant halves time; needs Arcana proficiency + correct tools. Materials: 75% chance in city, 25% in smaller settlements; recheck every 7 days.

## Trade Bars

| Bar | Value | Size |
|---|---|---|
| 2-lb silver | 10 GP | 5×2×½ in |
| 5-lb silver | 25 GP | 6×2×1 in |
| 5-lb gold | 250 GP | 5×2×¾ in |

50 coins of any type = 1 pound.

# TRAVEL & ENVIRONMENT

## Travel Terrain

| Terrain | Max Pace | Encounter Dist | Forage DC | Nav DC | Search DC |
|---|---|---|---|---|---|
| Arctic | Fast* | 6d6×10 ft | 20 | 10 | 10 |
| Coastal | Normal | 2d10×10 ft | 10 | 5 | 15 |
| Desert | Normal | 6d6×10 ft | 20 | 10 | 10 |
| Forest | Normal | 2d8×10 ft | 10 | 15 | 15 |
| Grassland | Fast | 6d6×10 ft | 15 | 5 | 15 |
| Hill | Normal | 2d10×10 ft | 15 | 10 | 15 |
| Mountain | Slow | 4d10×10 ft | 20 | 15 | 20 |
| Swamp | Slow | 2d8×10 ft | 10 | 15 | 20 |
| Underdark | Normal | 2d6×10 ft | 20 | 10 | 20 |
| Urban | Normal | 2d6×10 ft | 20 | 15 | 15 |
| Waterborne | Special† | 6d6×10 ft | 15 | 10 | 15 |

*Fast in arctic requires skis. †Waterborne pace depends on vehicle.

**Pace modifiers**: Good road bumps pace up one step. Slowest party member's speed caps pace. Beyond 8 hrs/day: Con save DC 10 + 1 per extra hour or 1 Exhaustion level.

## Weather — Roll 1d20 three times

| Roll | Temperature | Wind | Precipitation |
|---|---|---|---|
| 1–12 | — | None | None |
| 1–14 | Normal | — | — |
| 13–17 | — | Light | Light rain/snow |
| 15–17 | 1d4×10 °F colder | — | — |
| 18–20 | 1d4×10 °F hotter | Strong | Heavy rain/snow |

## Visibility & Audible Distance

| Audible | Distance |
|---|---|
| Quiet | 2d6 × 5 ft |
| Normal | 2d6 × 10 ft |
| Very loud | 2d6 × 50 ft |

| Underwater | Encounter Distance |
|---|---|
| Clear water, Bright Light | 60 ft |
| Clear water, Dim Light | 30 ft |
| Murky/Darkness | 10 ft |

**Outdoors**: ~2 miles clear; 40 miles from a height; rain limits to 1 mile; fog 100–300 ft. Sea crow's nest: 10 miles clear (half if overcast).

## Journey Stage Procedure

For each stage:
1. **Set pace** (Slow/Normal/Fast, capped by terrain)
2. **Narrate travel**; resolve challenges (encounter, getting lost, obstacle, foraging, search)
3. **Track food/water consumption**
4. **Track progress** on map + Travel Planner

**Getting lost**: Wis (Survival) check, DC from terrain table. Fail = stage takes 1d6×10% longer.

## Environmental Hazards

- **Extreme cold (≤0°F)**: Con save DC 10 each hour; fail = 1 Exhaustion
- **Extreme heat (≥100°F)**: Con save DC 10 each hour
- **High altitude (≥10K ft)**: 1 hour counts as 2 for travel duration. Acclimate after 30 days. Above 20K ft: no acclimation unless native.
- **Heavy precipitation**: Lightly Obscured, Disadv on Wis (Perception), extinguishes flames
- **Strong wind**: Disadv on ranged attacks; extinguishes flames; flying creature must land
- **Slippery ice**: Difficult terrain; first time entering or starting turn = DC 10 Dex save or Prone
- **Thin ice**: 3d10×10 lbs/10-ft square tolerance
- **Deep water (>100 ft)**: Con save DC 10 each hour without Swim Speed

# COMBAT MANAGEMENT

## Initiative

- DM decides when initiative rolls
- Trigger-acting character may roll with Advantage
- Surprise: surprised creatures get Disadv on initiative

## Combat Narration

- Describe damage in flavor, not just "10 damage"
- At half HP (Bloodied), describe visible wounds
- Confirm immunities when revealed ("your Fire Bolt does nothing to it")
- **Telegraph monster spells** — describe V/S components for Counterspell

## Monster Behavior

- Fight or flee uncertainty? → DC 10 Wis save (leader for group)
- **Flee triggers**: monster starts turn Bloodied AND more than half allies dead/Incapacitated
- Sapient creatures avoid suicide battles when out-matched

## Doors

| Door | AC | HP | DC to Open |
|---|---|---|---|
| Glass | 13 | 4 | 10 |
| Wooden | 15 | 18 | 15 |
| Stone | 17 | 40 | 20 |
| Metal | 19 | 72 | 25 |

Bigger doors: 2-3× HP, +5 DC.

## Locks

| Quality | DC | Complexity | Time |
|---|---|---|---|
| Inferior | 10 | Simple | 1 action |
| Good | 15 | Complex | 1 minute |
| Superior | 20 | — | — |

## Fear DCs

| Sample | DC |
|---|---|
| Harmless terrifying apparition | 10 |
| Illusory worst-fear manifestation | 15 |
| Portal opens to nightmarish realm | 20 |

## Mental Stress

| Stress Source | DC | Psychic Damage |
|---|---|---|
| Hallucinogen | 10 | 1d6 |
| Fiendish idol | 15 | 3d6 |
| Far Realm exposure | 20 | 9d6 |

**Prolonged effects**:
- Short-term (1d10 min): Frightened/Incapacitated/Stunned; cure with Calm Emotions
- Long-term (1d10 days): Disadv on checks; cure with Greater Restoration
- Indefinite: lasting madness; magical or long-term RP cure

# CHARACTER ADVANCEMENT

## XP-based or Milestone

**Session-based pace (alternative)**:
- L2 after session 1, L3 after 1 more, L4 after 2 more
- 2–3 sessions per level thereafter
- Above L10: faster (1 level per 1–2 sessions)

## Training to Gain Levels (optional)

| Level Attained | Time | Cost |
|---|---|---|
| 2–4 | 10 days | 20 GP |
| 5–10 | 20 days | 40 GP |
| 11–16 | 30 days | 60 GP |
| 17–20 | 40 days | 80 GP |

# NPCs

## Quick NPC Formula (6 elements, DMG Ch. 3)

1. **Name** (use tables below)
2. **Appearance** + distinctive feature
3. **Personality** — 1–2 adjectives
4. **Stat block** — Monster Manual reference (e.g., Veteran, Mage, Bandit)
5. **Mannerism** — verbal/physical tic
6. **Goal** — short-term + long-term

## NPC Name Tables (6 themes)

**Standard given**: Alaric, Brina, Cedric, Dora, Edmund, Fenna, Garth, Hilde, Ivor, Joanna, Karric, Liesel
**Standard surname**: Brightwood, Coldcastle, Dunharrow, Elderdusk, Fairhaven, Grimward, Hollowmere, Ironvale, Kingsford, Larkhill, Mistwallow, Northgate

**Esoteric given**: Aelorai, Belvarric, Calistria, Dymara, Elathiel, Faelivrin, Gwynara, Holvas, Ithirel, Jorivan, Khellandra, Loremel
**Esoteric surname**: Aurivell, Brimshade, Cinderval, Drathmoor, Esemir, Faerywyn, Glimmerveil, Halcyondream, Ithilien, Jasperveil, Kaervyl, Lythiandra

**Mundane given**: Anne, Bert, Cara, Dan, Eli, Fran, Gus, Hilda, Ian, Jean, Karl, Lou
**Mundane surname**: Baker, Cooper, Drake, Fields, Glass, Hill, Lane, Mills, Smith, Tanner, Webb, Young

**Strong given**: Alden, Creel, Dain, Dorn, Flint, Glim, Henk, Krusk, Nox, Nyx, Rukh, Shan
**Strong surname**: Dench, Drog, Dusk, Holg, Horn, Imsh, Jask, Keth, Ku, Kung, Mott, Quaal

**Sinister given**: Arachne, Axyss, Carrion, Grinnus, Melkhis, Morthos, Nadir, Scandal, Skellendyre, Thaltus, Valkora, Vexander
**Sinister surname**: Doomwhisper, Dreadfield, Gallows, Hellstryke, Killraven, Nightblade, Norixius, Shadowfang, Valtar, Winterspell, Xandros, Zarkynzorn

**Whimsical given**: Cricket, Daisy, Dimble, Ellywick, Erky, Fiddlestyx, Fonkin, Golly, Mimsy, Pumpkin, Quarrel, Sybilwick
**Whimsical surname**: Borogove, Goldjoy, Hoddypeak, Huddle, Jollywind, Oneshoe, Scramblewise, Sunnyhill, Tallgrass, Timbers, Underbough, Wimbly

## Personality Adjectives (pick 1–2)

gruff, cheerful, suspicious, earnest, weary, ambitious, haughty, kind, stoic, anxious, secretive, garrulous, scholarly, pious, cynical, naive, wry, fiery, calm, manic, melancholic, shrewd, gentle, ruthless

## Distinctive Features (pick 1)

broken nose, scar across cheek, missing two fingers, deep tan, tattoo of black rose on shoulder, white streak in dark hair, soft lisp, booming laugh, always carries a worn book, eats sunflower seeds, mismatched gloves, smells of woodsmoke, speaks in riddles, hums while thinking, never makes eye contact, milky cataract, wears strange amulet

## Mannerisms (pick 1)

fidgets with a coin, taps table when impatient, trails off mid-sentence, punctuates with 'aye', quotes scripture, spits before answering, laughs at own jokes early, repeats key words, speaks slowly, swears in obscure language, compliments before correcting

## Sample Goals

settle an old grudge, find a missing family member, retire wealthy, uncover an ancient secret, build something lasting, atone for a past mistake, win someone's affection, best a hated rival, join a prestigious organization, leave town forever, amass forbidden knowledge, protect a vulnerable charge, complete a sacred quest, expose a corrupt leader, achieve mastery of a craft

## Stat Block Suggestions by Role

| Role | Stat Block |
|---|---|
| guard | Guard or Veteran |
| soldier | Veteran or Knight |
| thug | Thug or Bandit |
| spy | Spy or Assassin |
| noble | Noble or Knight |
| merchant | Commoner (or Noble if wealthy) |
| priest | Priest or Acolyte |
| scholar | Acolyte or Mage (lower-CR) |
| mage | Mage or Archmage |
| rogue | Bandit, Spy, or Assassin |
| innkeeper | Commoner |
| captain | Bandit Captain or Knight |
| artisan | Commoner |
| outlaw | Bandit, Berserker, or Bandit Captain |

# SETTLEMENTS

| Settlement | Population | Max Item Value |
|---|---|---|
| Village | up to 500 | 20 GP |
| Town | 501–5,000 | 2,000 GP |
| City | 5,001+ | 200,000 GP |

A village with specialists (alchemist, herbalist) may stock above-limit items.

# ADVENTURE DESIGN (4-step)

## Step 1: Lay Out the Premise
- Situation/conflict + setting + antagonist + tier
- What's unique and fun about this adventure?

## Step 2: Draw In the Players
- Personal hooks (PC background)
- Patron NPC offers quest
- Convergent hook (shared employer/threat)
- Mystery (party stumbles on it)
- Pitch (DM tells players upfront)
- **Happenstance (1d6)**: 1) find a letter; 2) other quest leads them in; 3) festival disrupted; 4) magical mishap; 5) caravan/ship forced into situation; 6) supernatural coincidence

## Step 3: Plan Encounters
- Mix social / exploration / combat
- 4–6 encounters per adventure
- Combat: use XP budget table; cap at 2–3 stat blocks
- Build for tension arc: intro → escalation → climax
- Plan rest opportunities (and occasional interruptions)

## Step 4: Bring It to an End
- Multiple endings (success / partial / failure)
- Award treasure (use Hoard table; aim for ~1 hoard/session)
- Plant hook for next adventure (1d6 bridges):
  1. Lieutenants seek revenge
  2. Villain flees to next location
  3. Clues suggest larger group
  4. Agents spy on PCs
  5. Travelers bring news
  6. Mysterious treasure leads onward

# CAMPAIGN DESIGN

## Fantasy Flavors

- **Heroic** (default): adventurers vs. monsters
- **Sword & Sorcery**: grim, greedy protagonists; mages as villains
- **Epic**: high stakes good vs. evil + romance
- **Mythic**: ancient legends; gods involved
- **Intrigue**: politics, espionage
- **Mystery**: investigation-driven
- **Swashbuckling**: derring-do, pirates
- **War**: military campaign
- **Dark**: horror, decay

## Tiers of Play

| Tier | Levels | Scope |
|---|---|---|
| 1 | 1–4 | Local heroes — town-saving |
| 2 | 5–10 | Regional heroes — region-wide threats |
| 3 | 11–16 | Realm-level heroes — kingdoms in danger |
| 4 | 17–20 | Multiversal heroes — gods, planes, mythic foes |

## 3-Conflict Structure

Maintain 3 simultaneous conflicts. When one resolves, replace it. Each has its own arc (introduction → development → climax) keyed to tier transitions (5, 11, 17).

## Session Zero Topics

- Hard limits (no-go topics)
- Soft limits (handle-with-care topics)
- Retraction policy (strict / relaxed / compromise — most use compromise)
- House rules
- Scheduling
- Character creation alignment with campaign
- Party bonds / patron / shared goal
- Tone and fantasy flavor

## Bringing the Party Together

1. **Bonding event** (wedding, festival, funeral)
2. **Happenstance** (quest call, accidental meeting)
3. **Mutual acquaintance** (patron NPC introduces)
4. **Pre-existing relationship** (built in character creation)

## Connecting Adventures

Time tracking: prefer seasons + festivals over calendar dates unless plot demands.

# BASTIONS (level 5+)

Player-owned strongholds. DM decides if bastions are available; players opt in/out.

## Acquisition

- PCs unlock Bastion at **level 5**
- Form is up to the player (tower, shrine, keep, guildhall, etc.)
- Built off-screen during early career, or inherited, or refurbished

## Special Facilities by Level

| Level | Total Special Facilities |
|---|---|
| 5 | 2 |
| 9 | 4 |
| 13 | 5 |
| 17 | 6 |

## Facility Space

| Space | Squares |
|---|---|
| Cramped | 4 |
| Roomy | 16 |
| Vast | 36 |

## Basic Facilities Cost

| Space | Cost | Time |
|---|---|---|
| Cramped | 500 GP | 20 days |
| Roomy | 1,000 GP | 45 days |
| Vast | 3,000 GP | 125 days |

Enlarge: Cramped→Roomy 500 GP/25d; Roomy→Vast 2,000 GP/80d.

## The 6 Bastion Orders

- **Craft** — hirelings create an item
- **Empower** — temporary boost for PC or someone else
- **Harvest** — gather a resource
- **Maintain** — entire Bastion focuses on upkeep (triggers Event roll)
- **Recruit** — bring in new creatures (often Bastion Defenders)
- **Research** — gather information
- **Trade** — buy/sell goods/services

**Bastion turn cadence**: every 7 days game time. Maintain is the default if PC is absent.

## Special Facilities (by unlock level)

**L5**: Arcane Study (Craft), Armory (Trade), Barrack (Recruit), Garden (Harvest), Library (Research), Sanctuary (Craft), Smithy (Craft), Storehouse (Trade), Workshop (Craft)

**L9**: Gaming Hall (Trade), Greenhouse (Harvest), Laboratory (Craft), Sacristy (Craft), Scriptorium (Craft), Stable (Trade), Teleportation Circle (Recruit), Theater (Empower), Training Area (Empower), Trophy Room (Research)

**L13**: Archive (Research), Meditation Chamber (Empower), Menagerie (Recruit), Observatory (Empower), Pub (Research), Reliquary (Harvest)

**L17**: Demiplane (Empower), Guildhall (Recruit), Sanctum (Empower), War Room (Recruit)

## Bastion Events — Roll 1d100

| Roll | Event |
|---|---|
| 01–50 | All Is Well |
| 51–55 | Attack |
| 56–58 | Criminal Hireling |
| 59–63 | Extraordinary Opportunity |
| 64–72 | Friendly Visitors |
| 73–76 | Guest |
| 77–79 | Lost Hirelings |
| 80–83 | Magical Discovery |
| 84–91 | Refugees |
| 92–98 | Request for Aid |
| 99–100 | Treasure |

### Event Effects
- **All Is Well**: Nothing happens; roll 1d8 for flavor (roof fixed, vermin down, ghost sighting, etc.)
- **Attack**: Bastion under attack; defenders + hirelings respond
- **Criminal Hireling**: Reveal a hireling's criminal past
- **Extraordinary Opportunity**: Host festival/research/noble for 500 GP; reroll on this table
- **Friendly Visitors**: NPCs pay 1d6 × 100 GP to briefly use a facility
- **Guest**: NPC arrives; brings info or complications
- **Lost Hirelings**: Some vanish; may need rescue
- **Magical Discovery**: Magical phenomenon manifests
- **Refugees**: Group seeks shelter; reputation impact
- **Request for Aid**: Local request; may seed side adventure
- **Treasure**: Bastion gains treasure

## Loss of Bastion

- **Divestiture**: PC abandons; quickly looted
- **Neglect**: No orders for [character level] consecutive turns; hirelings leave
- **Ruination**: Deck of Many Things Ruin card

# QUICK SESSION WORKFLOW

## Starting a Session
1. **Recap** (DM-led or player-led)
2. **Set the scene** with sensory description
3. **Run encounters** (mix types)
4. **End on a beat** (cliffhanger or natural pause)

## Combat Round Loop
1. Track initiative (hidden list for monsters works well)
2. On each monster turn:
   - Pick action per personality (1d8)
   - Telegraph spells/abilities
   - Describe attacks with sensory detail
   - Apply Bloodied threshold; flee check if Bloodied + half allies down
3. On each PC turn: prompt player; describe results

## Encounter Building Loop
1. Difficulty: Low / Moderate / High
2. Budget = per-character value × party size (XP table above)
3. Pick anchor monster (~25–60% of budget)
4. Fill remainder with minions
5. Add 1–2 environmental features
6. Pick personality 1d8

## Treasure Award Loop
1. After major encounter or milestone
2. Roll Hoard for the leader's CR (or use the Individual table per monster)
3. Roll magic item rarity per party level (1d100)
4. Match rarity to wish list or pick from theme table
5. Add hooks to magic items (lore, origin)

## NPC On-Demand Generation
1. Pick name theme
2. Roll a given + surname from that theme
3. Pick 1–2 personality adjectives
4. Add 1 distinctive feature + 1 mannerism
5. Pick a stat block from the role table
6. Give them a goal (1 short-term, 1 long-term)

## Bastion Turn Resolution
1. Confirm 7 days passed
2. PC issues orders (or Maintain default if absent)
3. If Maintain: roll 1d100 on Events table
4. Resolve event in cooperation with player
5. Apply outcomes (treasure, recruits, RP threads)

# WHAT THIS SKILL DOES NOT DO

- It does not replace the DMG/MM/PHB for full lookups
- It does not roll for the players (they roll their own dice)
- It does not enforce a specific virtual tabletop
- It does not include full monster stat blocks (use Monster Manual or D&D Beyond)
- Cosmology (planes), Greyhawk lore, and lore glossary are out of scope here

# FINAL CHECKLIST — every session

- [ ] Recap given
- [ ] Each PC got spotlight time
- [ ] Mixed encounter types (social/explore/combat)
- [ ] Treasure awarded at appropriate beat
- [ ] Limits honored
- [ ] Session ended on a beat
- [ ] Notes captured for next session
