# God Machines

- Contact: Mavor
- State: released
- Checked against: 0.1.96, game 7153.120364
- Plugin IDs: `godmachines`, `godmachines.voidshield`, `godmachines.warhorn`
- Harmony IDs: `godmachines.voidshield`, `godmachines.warhorn`, `godmachines.anchor`, `godmachines.archetype`, `godmachines.buildmenu`, `godmachines.craters`, `godmachines.footfall`, `godmachines.footpin`, `godmachines.footshake`, `godmachines.gunbearing`, `godmachines.hoverexhaust`, `godmachines.placementscale`, `godmachines.projectilevfx`, `godmachines.statextents`, `godmachines.tinertia`, `godmachines.titancurve`, `godmachines.titandirector`, `godmachines.weaponlighting`, `godmachines.whitelist`
- Asset folder: `GodMachines_Astraeus`, `GodMachines_Reaver`, `GodMachines_Warhound`, `GodMachines_Warlord`
- Class for other mods: none

The mod keeps every plugin ID and Harmony ID that starts with `godmachines`.

## Exceptions to specs

| Spec | What this mod does differently | Reason |
|---|---|---|
| patching-game-methods | Sets `GameConfiguration.MaxClearance` to 11 even if another mod set it higher | Released before the spec |
| patching-game-methods | Does not add its version to the online checksum | Released before the spec |

## Names and IDs

| ID or name | Kind | Note |
|---|---|---|
| `unit_astraeus` | unit | |
| `strat_col_astraeus_spm` | call-in group | |
| `strat_astraeus` | call-in | |
| `wpn_astraeus_coax_stubber` | weapon | |
| `wpn_astraeus_front_lasripper` | weapon | |
| `wpn_astraeus_lasripper` | weapon | |
| `wpn_astraeus_macro_accelerator` | weapon | |
| `prjctl_astraeus_lasripper` | projectile | |
| `prjctl_astraeus_macro_accelerator` | projectile | |
| `expl_astraeus_destruction` | explosion | |
| `shi_astraeus_void` | shield | |
| `abi_astraeus_void_intensity` | ability | |
| `upg_astraeus_void_intensity` | upgrade | |
| `aed_astraeus_void_breach` | area effect | |
| `vet_astraeus` | veterancy | |
| `astraeus_standard` | vehicle data | |
| `astraeus` | Army Painter unit | |
| `unit_reaver` | unit | |
| `strat_col_reaver` | call-in group | |
| `strat_col_reaver_spm` | call-in group | |
| `strat_reaver` | call-in | |
| `bdg_reaver` | building | |
| `con_reaver` | build option | |
| `wpn_reaver_arm_l` | weapon | |
| `wpn_reaver_arm_r` | weapon | |
| `wpn_reaver_carapace` | weapon | |
| `expl_reaver_arm_l` | explosion | |
| `expl_reaver_arm_r` | explosion | |
| `expl_reaver_carapace` | explosion | |
| `shi_reaver_void` | shield | |
| `abi_reaver_void_intensity` | ability | |
| `upg_reaver_void_intensity` | upgrade | |
| `aed_reaver_void_breach` | area effect | |
| `vet_reaver` | veterancy | |
| `reaver_standard` | vehicle data | |
| `reaver` | Army Painter unit | |
| `unit_warhound` | unit | |
| `strat_col_warhound` | call-in group | |
| `strat_col_warhound_spm` | call-in group | |
| `strat_warhound` | call-in | |
| `bdg_warhound` | building | |
| `con_warhound` | build option | |
| `wpn_warhound_arm_l` | weapon | |
| `wpn_warhound_arm_r` | weapon | |
| `prjctl_warhound_arm_r` | projectile | |
| `expl_warhound_arm_l` | explosion | |
| `shi_warhound_void` | shield | |
| `abi_warhound_void_intensity` | ability | |
| `upg_warhound_void_intensity` | upgrade | |
| `aed_warhound_void_breach` | area effect | |
| `vet_warhound` | veterancy | |
| `vfx_warhound_impact` | effect | |
| `vfx_warhound_reentry` | effect | |
| `rte_warhound` | route | |
| `warhound_standard` | vehicle data | |
| `warhound` | Army Painter unit | |
| `unit_warlord` | unit | |
| `strat_col_warlord` | call-in group | |
| `strat_col_warlord_spm` | call-in group | |
| `strat_warlord` | call-in | |
| `bdg_warlord` | building | |
| `con_warlord` | build option | |
| `wpn_warlord_arm` | weapon | |
| `wpn_warlord_carapace` | weapon | |
| `wpn_warlord_crew` | weapon | |
| `wpn_warlord_pd` | weapon | |
| `expl_warlord_arm_core` | explosion | |
| `expl_warlord_arm_outer` | explosion | |
| `expl_warlord_carapace_core` | explosion | |
| `expl_warlord_carapace_outer` | explosion | |
| `expl_warlord_death` | explosion | |
| `shi_warlord_void` | shield | |
| `abi_warlord_void_intensity` | ability | |
| `upg_warlord_void_intensity` | upgrade | |
| `aed_warlord_void_breach` | area effect | |
| `vet_warlord` | veterancy | |
| `warlord_standard` | vehicle data | |
| `warlord` | Army Painter unit | |
| `TitanPrimary` | Army Painter material | |
| `TitanSecondary` | Army Painter material | |
| `TitanHelmet` | Army Painter material | |
| `TitanTrim` | Army Painter material | |
| `TitanEyes` | Army Painter material | |
| `WarhoundEyes` | Army Painter material | |
| `mars_classic` | Army Painter scheme | The game's own `mars` scheme, moved here |

## Patched game methods

| Method | Patch | Skips the method? | Purpose |
|---|---|---|---|
| `ConfigDataProviderSystem.RegisterEntity` | postfix | no | Finds the mod's units when they appear |
| `ConfigDataProviderSystem.ReregisterEntity` | postfix | no | Same |
| `CombatSystem.Prepare` | prefix | no | The mod's work for each simulation tick |
| `StatsSystemsCenter.PrepareModifierSystems` | prefix | no | Raises the armour limits |
| `SteeringModelV4.AdvanceSpatialState` | prefix, postfix | no | Steering of titans and the hover tank |
| `UnitBehaviour.TurnTowards` | prefix | for the mod's own units | Turns a unit until its guns bear |
| `ProjectileSystem.CreateProjectile` | postfix | no | No effect in this version |
| `WeaponExtensionSystem_SimpleDamage.Attack` | native detour | for the mod's own weapons | No effect in this version |
| `Chargeable.StartCharge` | native detour | no | No effect in this version |
| `ShieldedArea.Init` | postfix | no | Void shields |
| `ShieldingSystemService.Update` | postfix | no | Void shields |
| `ShieldingSystemService.OnShieldAdded` | postfix | no | Void shields |
| `EffectManager.HandleRangedAttackImpact` | prefix | for hits on a void shield of the mod | Shows the hit on the shield |
| `EffectManager.HandleAreaOfEffectImpact` | prefix | for hits on a void shield of the mod | Shows the hit on the shield |
| `EffectManager.HandlePersistentWeaponAttackStarted` | postfix | no | Beam effects |
| `EffectManager.HandlePersistentWeaponAttackStopped` | postfix | no | Beam effects |
| `EffectManager.HandleHitRangedAttack` | postfix | no | Gatling effects |
| `EffectManager.CreateImpactEffect` | postfix | no | Craters of titan weapons |
| `CombatSoundModule.HandleMissedRangedAttackEvent` | postfix | no | Gatling effects |
| `ModelInstanceVfxController.InitializeVehicleConfigs` | postfix | no | Idle effects of the mod's units |
| `ProjectileVisualPuppet.Show` | prefix | no | Drops the effect kept from an earlier shot, for every projectile |
| `ShurikenPooledVFX.Play` | postfix | no | Scene light when a titan weapon fires |
| `AnimatorVisualWeaponAnimationModule.StartAttack` | postfix | no | Recoil |
| `Leg.Process` | prefix | no | Footstep timing |
| `WalkerIKFootHandler.Init` | postfix | no | Footstep timing |
| `CameraManager.PlayCameraShake` | prefix | for the mod's own footsteps, when far from the camera | Limits the shake |
| `ConstructionSystem.RegisterEntityOption` | postfix | no | Adds the mod's build options |
| `AbstractConstructionModel.RefreshConstructionOptions` | postfix | no | Hides the third build menu row when it is empty |
| `ConstructionPlacementInputMode.ActivatePlacementGrid` | prefix, finalizer | no | Placement size of the mod's buildings |
| `ContinuousStructurePlacement.Activate` | prefix | for the mod's own buildings | Runs it again with a smaller footprint |
| `StratagemSystem.RegisterStratagemToBattleSlot` | prefix | for the mod's own call-ins | Adds them after the game's own |
| `StratagemSystem.Prepare` | prefix | no | Same |
| `DropStratagemAgent.Update` | prefix | while an AI player saves for a titan | AI players buy titans |
| `DropStratagemAgent.Execute` | prefix | for the mod's own call-ins | AI players buy titans |
| `BombardmentStratagemAgent.Update` | prefix | while an AI player saves for a titan | AI players buy titans |
| `Blackboard.Update` | postfix | no | AI players buy titans |
| `Blackboard.get_BlockedResourcesAmount` | postfix | no | AI players buy titans |
| `HealthBarViewModel.UpdateArmourOfContemptProgress` | postfix | no | Shield bar |
| `UpgradeSlotItemViewModel.Initialize` | postfix | no | Icons of the shield switch |
| `UpgradeSlotItemViewModel.ReInitialize` | postfix | no | Icons of the shield switch |
| `UpgradeSlotItemViewModel.Refresh` | postfix | no | Icons of the shield switch |
| `SingleUpgradeSlotItemViewModel.Initialize` | postfix | no | Icons of the shield switch |
| `SingleUpgradeSlotItemViewModel.ReInitialize` | postfix | no | Icons of the shield switch |
| `SingleUpgradeSlotItemViewModel.RefreshSlotted` | postfix | no | Icons of the shield switch |
| `AbilityUpgradeSlotItemViewModel.Initialize` | postfix | no | Icons of the shield switch |
| `ArmyPainterSchemeData.Deserialize` | postfix | no | Adds the mod's units to each scheme |
| `ArmyPainterViewModel.TryAddArchetype` | prefix, postfix | no | Lists the mod's units |
| `ArmyPainterViewModel.RefreshSlots` | postfix | no | Lists the mod's units |
| `ArmyPainterViewModel.OnChangeColor` | postfix | no | Titan colours |
| `ArmyPainterMaterial.SetColor` | prefix | no | Titan colours |

## Changed game values and files

| Value or file | Change | Effect on other mods |
|---|---|---|
| `GameConfiguration.MaxClearance` | 5.6 to 11 | A higher value is lowered to 11 |
| `GameConfiguration.MaxArmor` | 10 to 30 | A higher value stays |
| `StatValueExtents Armor` | maximum raised to 30 | A higher value stays |
| `StatValueExtents ArmorPenetration` | maximum raised to 30 | A higher value stays |
| `RTSCameraProfile.MaxZoomDistance` | 130 to 186 (x 1.2 + 30) | Two mods that both scale it add up |
| `EntityConstructionViewModel.SlotCount` | 10 to 15, in the class's method table | A Harmony patch on `get_SlotCount` does not run for this class |
| `VisibilityDistanceGroup.Huge` | detail distances set to 2.69 times those of Large | Applies to every unit in the group, and is set again when it changes |
| `HDShadowSettings.maxShadowDistance` | raised, up to 500 m, while a titan is on screen | None when no titan is on screen |
| `mars` | the built-in Army Painter scheme is replaced by Imperial Blue | The game's own scheme is `mars_classic` |
