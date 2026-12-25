# Patch a game method or change a game value

- Version: draft
- Tested on: not tested

## Rules

1. Use your plugin's GUID as your Harmony ID, so that other mods can order their patches around yours.
2. Use a postfix when it can do the job. A prefix that returns `false` skips the game's method for every mod.
3. Change only your own mod's objects, and let the game handle all others.
4. Catch your own errors inside the patch, so that they do not stop the game or another mod.
5. Set a value instead of multiplying the current one, because your patch can run twice on the same object.
6. Raise a shared limit only if yours is higher. Never lower it.
7. List every patched method and changed base-game value in your registry file.

## Check

Install another mod that patches the same method. Both mods work, and base-game objects behave as before.
