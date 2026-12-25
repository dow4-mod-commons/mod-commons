# Patch a game method or change a game value

- Version: draft
- Tested on: not tested

## Rules

1. Change the game while it runs. Never replace or edit a base-game file.
2. Skip the game's method only when one of your own objects is involved. In all other cases, and when your patch fails, let it run.
3. Catch errors in every patch, and install each patch on its own, so that one failure does not stop the others.
4. Do not patch a very short method, such as one that only returns a number. The game shares one copy of identical code, so your patch can change methods that have nothing to do with it.
5. Make each change once. Check first that it is not already there.
6. Raise a shared limit only if it is lower than you need. Never lower it.
7. If your mod changes how a match plays, add its version to the game's online checksum. Combine it with the value that is there. Players with different mods then cannot join each other and lose sync.
8. List every patched method and changed base-game value in your registry file.

## Check

Install another mod that patches the same method. Both mods work, and base-game units behave as before.
