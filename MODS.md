# Registered mods

This page is made from [registry/](https://github.com/dow4-mod-commons/mod-commons/tree/main/registry) after each merge. To change it, change your mod's file there.

| Mod | Contact | Plugin IDs | Last change |
|---|---|---|---|
| [AI Apocalypse - Chaos](https://github.com/dow4-mod-commons/mod-commons/blob/main/registry/ai-apocalypse-chaos.md) | Demeisen | `demeisen.aia.chaos` | 2026-12-27 |
| [Better Hotkeys](https://github.com/dow4-mod-commons/mod-commons/blob/main/registry/better-hotkeys.md) | NewbornAI | `dow4.betterhotkeys` | 2026-12-27 |
| [DoW4 Armoury](https://github.com/dow4-mod-commons/mod-commons/blob/main/registry/dow4-armoury.md) | Uriel1339 | `com.dow4painter.armoury` | 2026-12-27 |
| [DoW4 Beam Colours](https://github.com/dow4-mod-commons/mod-commons/blob/main/registry/dow4-beam-colours.md) | Uriel1339 | `com.dow4painter.beamcolours` | 2026-12-27 |
| [DoW4 Factions](https://github.com/dow4-mod-commons/mod-commons/blob/main/registry/dow4-factions.md) | narfman0 | `narfman0.dow4.factions`, `narfman0.dow4.tyranids` | 2026-12-26 |
| [DoW4 Painter](https://github.com/dow4-mod-commons/mod-commons/blob/main/registry/dow4-painter.md) | Uriel1339 | `com.dow4painter.ingame`, `com.uriel1339.dow4painter.freehand` | 2026-12-27 |
| [DoW4 Scheme Picker](https://github.com/dow4-mod-commons/mod-commons/blob/main/registry/dow4-scheme-picker.md) | Uriel1339 | `com.dow4painter.schemepicker` | 2026-12-27 |
| [God Machines](https://github.com/dow4-mod-commons/mod-commons/blob/main/registry/god-machines.md) | its_me_LJC | `godmachines` | 2026-12-29 |
| [Land Raider Mk II](https://github.com/dow4-mod-commons/mod-commons/blob/main/registry/land-raider.md) | kasrkin94 | `landraider.livetest.mk2apreview` | 2026-12-30 |
| [Skorpius Walker](https://github.com/dow4-mod-commons/mod-commons/blob/main/registry/skorpius-walker.md) | kasrkin94 | `skorpius.walker.visual` | 2026-12-30 |

## What they add

### [patching-game-methods](https://github.com/dow4-mod-commons/mod-commons/blob/main/specs/patching-game-methods.md)

- Better Hotkeys: takes over the keys of the command card, build menu, buildings and control groups, and rebinds game keys; sends only normal player commands
- DoW4 Armoury: extra pieces (helmets, heads, pauldrons, back pieces) drawn on Army Painter units
- DoW4 Beam Colours: beam and laser effects take the army's colours
- DoW4 Factions: resource income, skirmish AI lookups and upgrade whitelists of slots that play one of those factions
- DoW4 Painter: painted patterns, gradients, stencils, decals and Freehand on units, scheme colours for every army in battle
- DoW4 Scheme Picker: AI armies get a scheme (picked or random)
- God Machines: the camera zooms out further, the Imperial Blue colour scheme, the build menu holds 15 buildings instead of 10 (a third row)
- Land Raider Mk II: changes the Land Raider's hull, weapon visuals and selection portrait binding
- Skorpius Walker: replaces the deployed Skorpius Disintegrator model with a six-legged walker in single-player skirmish. The gun model and recoil follow the existing Belleros or Ferrumite choice. Menus, wrecks and Wargear rules stay with the game.

### [mod-to-mod](https://github.com/dow4-mod-commons/mod-commons/blob/main/specs/mod-to-mod.md)

- DoW4 Armoury: uses DoW4 Painter's scheme extras when it is installed
- DoW4 Painter: scheme extras, so other mods' settings travel with scheme codes

### [add-unit](https://github.com/dow4-mod-commons/mod-commons/blob/main/specs/add-unit.md)

- God Machines: Warlord Titan, Reaver Titan, Warhound Titan, Astraeus super-heavy tank, Gargant, Mega Stompa, Stompa, and the building Titanicus Teleportarium
- Land Raider Mk II: the standard Land Raider from the Space Marine Armoury after Heavy Armour Attachment in single-player skirmish

### [add-faction](https://github.com/dow4-mod-commons/mod-commons/blob/main/specs/drafts/add-faction.md)

- AI Apocalypse - Chaos: Chaos Undivided
- DoW4 Factions: Eldar, Dark Eldar, Tau Empire, Sisters of Battle, Inquisition, Chaos Daemons, Chaos Space Marines, Tyranids

### [add-ui-element](https://github.com/dow4-mod-commons/mod-commons/blob/main/specs/add-ui-element.md)

- AI Apocalypse - Chaos: Chaos RANK UI
- Better Hotkeys: an in-game hotkey editor, a buildings bar above the unit bar (off by default), key badges on the HUD's buttons
- DoW4 Armoury: the Armoury panel in the Army Painter
- DoW4 Beam Colours: beam colour settings, a Beam Effects row for multiplayer
- DoW4 Factions: a lobby entry for each faction (its number is taken at run time, from 30 down), their HUD colours and resource names
- DoW4 Painter: Basic, Advanced and dow4painter.com tabs in the Army Painter, the Studio panel, the Freehand brush bar, scheme codes
- DoW4 Scheme Picker: a Scheme column in the skirmish lobby
- God Machines: an Army Painter entry for each unit, a void shield bar above the health bar, the match option AI Can Buy Titans (option number 1000)
- Land Raider Mk II: a Land Raider production card in the Armoury. The selection panel can still show the Repulsor portrait in 0.3.7-alpha.1.
