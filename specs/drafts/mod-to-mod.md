# Use or offer a feature between mods

- Version: draft
- Tested on: not tested

## Rules

1. Offer features through one public class, and name it in your registry file. Everything else in your mod is private.
2. Do not remove or change a released member of that class. Add a new one.
3. Depend on another mod by its GUID. Use a soft dependency if your mod can run without it.
4. Do not include another mod's files in yours.

## Check

Start the game without the other mod. A mod with a soft dependency loads with no errors.
