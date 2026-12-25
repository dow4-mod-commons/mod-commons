# Name anything

- Version: draft
- Tested on: not tested

## Rules

1. Claim one short prefix in the registry. The first claim keeps it.
2. Start every new name that the game loads with your prefix, such as `mymod_unit_scout`. This covers IDs, assets, bundles and settings keys.
3. Never use a base-game ID for new content.
4. Do not rename anything after release, because other mods can refer to it.
5. List names that do not have your prefix in your registry file.

## Check

`python tools/check.py` prints `ok`, and every new name starts with your prefix or is in your registry file.
