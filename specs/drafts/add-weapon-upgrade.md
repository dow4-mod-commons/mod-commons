# Add a weapon upgrade to a unit

- Version: draft
- Tested on: Land Raider development builds in single-player skirmishes on 7153.120364. Both upgrades came from Land Raider.
- In game: Tanks kept the roof weapon through a variant change. The reverse order also worked. Each observed purchase cost 100 Requisition and 20 Power. A later build required a restart after battle.
- Offline: Cancellation, retry and cleanup with a simulated partner passed. Two independent upgrade mods, in-game refunds and firing both purchased weapons together remain unverified.

## Rules

1. When extending a shared list, append your option once. Preserve existing choices, order, prices, requirements and defaults, even if registration fails. For a full display, follow `add-ui-element` rule 2.
2. Change only your own copies of weapons, projectiles and effects. Another upgrade may use the originals.
3. Handle only your own orders and cancellations. Match the player, unit, slot and option. Keep valid orders working when selection changes or another mod adds or reorders slots or choices.
4. Alternatives in the same slot may replace each other. Keep upgrades in independent slots even when a purchase replaces the unit. For example, changing the main gun must preserve a separately purchased roof gun.
5. Remove only your own entries. Preserve later additions even if another mod edits a list in place or replaces only its simulation array. Keep the authoring and simulation entries paired.

## Check

Use two mods that upgrade different slots on the same unit type. Record the choices, prices and any cancellation refunds with each mod alone. With both active, check that the original choices remain and each addition appears once at its usual price.

Try the previously available choices on fresh units. Distinguish missing registration, a hidden button and a refused order. Report a game limit only if confirmed. If a purchase is blocked, report the first failure and leave the combined purchase unverified.

Otherwise build two units. Buy both upgrades on the first, selecting the second while an order runs. Repeat in reverse purchase order on fresh units. Fire each weapon. Check one charge per paid upgrade and unchanged starting equipment on the second unit and a later recruit.

Where supported, cancel each upgrade in turn with the other already installed. Check that the installed weapon still works and the refund matches the single-mod result. Retry the cancelled purchase.

Offline, add a slot, reorder slots and add a choice to a shared slot in separate tests. Retry the original orders in each test. Cancel each upgrade in turn and deliver its completion late. It must stay cancelled. Start a new order and verify that a delayed cancellation for the other mod's order leaves it intact.

Test cleanup with a partner slot registered before and after yours. Append it to the authoring list and replace the simulation array. Separately, append a partner choice to both option lists of a shared slot. Remove your entries. Both lists must agree, retain the partner's additions and contain no stale entries.

Report the game build, mod versions, load and purchase order, and the first difference from the single-mod results. Label simulations separately from gameplay.
