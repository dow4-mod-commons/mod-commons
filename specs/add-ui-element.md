# Add a UI element

- Version: 1
- Tested on: game build 7153, with God Machines 0.1.96 alone

## Rules

1. Add your element to the game's own list or screen, and let the game draw it. Do not replace the screen.
2. If a list has no room left, add slots at its end. Show them only when something is in them.
3. Do not move, hide or rename elements that are not yours.
4. Give each text its own key that contains your ID, and add it again when the player changes the language.
5. If you add a number to one of the game's fixed lists, such as its match options, write that number in your registry file, on the line for this spec. Two mods with the same number read each other's setting.

## Check

Install another mod that adds an element to the same screen. Both can be seen and used.
