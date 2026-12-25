# Specs

Each activity has one spec: a short list of rules that keep mods from colliding. How you build the rest is up to you.

A file in `specs/` is enshrined, so every mod follows it. A file in `specs/drafts/` is a proposal. If it is in neither, nobody has written it yet.

| Activity | File |
|---|---|
| Name anything | `names-and-ids.md` |
| Patch a game method or change a game value | `patching-game-methods.md` |
| Use or offer a feature between mods | `mod-to-mod.md` |
| Add a unit | `add-unit.md` |
| Add a weapon upgrade to a unit | `add-weapon-upgrade.md` |
| Add a faction | `add-faction.md` |
| Add a UI element | `add-ui-element.md` |

The first two apply to every activity, and the others do not repeat them. Each mod's file in `registry/` lists what the mod adds under these names, also when nobody has written the spec yet. To add an activity, propose a new row. It must not overlap a row that exists.

## Write a spec

Copy [TEMPLATE.md](TEMPLATE.md) to `specs/drafts/<file>` and open a pull request. Drafts need no votes. If a draft exists, improve that one.

- A rule belongs in a spec only if two mods can collide when one of them breaks it. Leave out advice, build steps and code.
- Keep it as short as you can. The check rejects an enshrined spec of more than 30 lines.
- `python tools/check.py specs/drafts/<file>` lists what is missing before it can be enshrined.

## Enshrine or change a spec

A maintainer enshrined the first five specs without votes, as a starting point. Every change after that is voted on, also to those five.

Open a pull request that moves the draft to `specs/`, or that edits the enshrined file. Change one spec per pull request. It passes when:

1. It prevents a collision that the current text does not, or says the same in fewer words.
2. It has been open for seven days, so that everyone had a chance to test it.
3. Two accounts other than the author's have voted for it.
4. No objection is open, and the check passes.

If it changes after a vote, that vote no longer counts and the account votes again. Each change adds 1 to the version. New work follows the newest version. A released mod follows it when it can.

### Votes

Any GitHub account can vote, without an invitation. A vote is a review on the pull request, and the check counts them. One person has one vote, so vote from one account only.

- **For** (approve): your mod follows the rules, and the spec's check worked. Give the game build and the other mod you tested with.
- **Against** (request changes): name the rule that fails to prevent a collision, breaks a mod or is not needed, and say what would fix it.

A review without a test result or a named rule is not a vote. A maintainer may dismiss it and say why, and may refuse votes that seem to come from one person. If voters cannot agree, the people behind the mods decide in the issue, and a maintainer breaks a tie.

## Approvals

| Files | Needed to merge |
|---|---|
| `registry/<mod>.md`, `specs/drafts/` | The check |
| An enshrined spec | The check, which counts the votes and the days |
| Everything else, including this page, the template, the skill and the check itself | The check and one maintainer |
