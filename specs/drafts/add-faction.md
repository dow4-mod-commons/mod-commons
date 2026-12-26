# Add a faction

- Version: draft
- Tested on: game build 7153, with DoW4 Factions alone (eight factions) and a simulated second mod

## Rules

1. Give the faction a lobby number from 7 to 30. The game keeps sets of factions as bits of one 32-bit number: 0 to 5 are the base game's, and 6 is the bit of the map's destructibles.
2. Do not fix the number. When the lobby builds its faction list, take a number that is not in the list yet, and add your faction after the entries that are there. A number written in your mod is only a wish.
3. If a number you hold shows up in the list from another mod, move to a free one before you offer your faction.
4. Give every unit, building, upgrade, research and text of the faction its own IDs. If the faction borrows a base faction's rules, copy that data. Do not change the base faction's.
5. Change income, AI, HUD and whitelists only for a slot that plays your faction.
6. Do not offer the faction in a multiplayer lobby unless every player has it.

## Check

Install another mod that adds a faction. Both are in the lobby list, each starts a match as itself, and a base-game faction in the same match is unchanged.
