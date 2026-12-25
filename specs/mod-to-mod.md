# Use or offer a feature between mods

- Version: 1
- Tested on: game build 7153, with one main mod and one add-on

## Rules

1. The main mod works alone. It never needs or names an add-on.
2. The add-on has its own plugin ID, files and version.
3. The add-on names the main mod as a dependency, with the lowest version it works with.
4. The add-on makes its changes after the main mod has loaded. Before it changes a value, it checks that the value is the one it expects. If not, it skips the change and writes a line in the log.
5. Repair a mistake of the main mod in the main mod, not in the add-on.

## Check

Start the game with the main mod alone, then with both. Both starts work, and the log names every change that was skipped.
