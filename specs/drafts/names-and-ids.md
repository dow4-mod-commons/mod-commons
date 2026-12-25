# Name anything

- Version: draft
- Tested on: not tested

## Rules

1. Name things as the game does: the kind, then your own name, such as `unit_ironclad`, `wpn_ironclad_arm` or `upg_ironclad_shield`.
2. Never use an ID that the base game or another mod has. The game keeps the first item with an ID and refuses the second.
3. List every new ID in your registry file. The first claim keeps it.
4. Choose one short plugin ID. Start your other plugin IDs and your Harmony IDs with it, such as `mymod` and `mymod.shield`.
5. Put your assets in one folder of your own, `Addressables/<your mod>`, and give the folder, catalog and bundles your mod's name. The game refuses the bundles of a second pack with the same name.

## Check

`python tools/check.py` prints `ok`. With another mod installed, the game log has no line that says an ID "already existed".
