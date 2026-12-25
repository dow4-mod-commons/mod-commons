import tempfile
import unittest
from pathlib import Path

import check

MOD = """# {name}

- Contact: {name}-dev
- Plugin IDs: `{plugin}`
- Harmony IDs: `{plugin}`, `{plugin}.shield`
- Asset folder: `{name}`

## Names and IDs

| ID or name | Kind | Note |
|---|---|---|
| `{unit}` | unit | |

## Patched game methods

| Method | Patch | Skips the method? | Purpose |
|---|---|---|---|
| `Unit.Spawn` | postfix | no | |
| `Unit.Move` | prefix | {skips} | |
"""

SPEC = """# Add a unit

- Version: 1
- Tested on: build 123

## Rules

1. Add a new unit.

## Check

Both units can be built.
"""


class Check(unittest.TestCase):
    def registry(self, *mods):
        with tempfile.TemporaryDirectory() as d:
            for m in mods:
                (Path(d) / f"{m['name']}.md").write_text(MOD.format(**m), encoding="utf-8")
            return check.registry(Path(d))

    def test_separate_mods_pass(self):
        self.assertEqual(self.registry(
            dict(name="a", plugin="aa", unit="unit_a", skips="no"),
            dict(name="b", plugin="bb", unit="unit_b", skips="own units only")), ([], []))

    def test_same_names_fail_and_double_skip_warns(self):
        errors, warnings = self.registry(
            dict(name="a", plugin="aa", unit="unit_x", skips="own units only"),
            dict(name="b", plugin="aa", unit="Unit_X", skips="yes"))
        self.assertEqual(errors, ["Plugin ID aa is claimed by a.md, b.md", "Harmony ID aa is claimed by a.md, b.md",
                                  "Harmony ID aa.shield is claimed by a.md, b.md", "ID unit_x is claimed by a.md, b.md"])
        self.assertEqual(warnings, ["a.md, b.md all can skip Unit.Move"])

    def test_empty_template_fails(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "a.md").write_text((check.ROOT / "registry/TEMPLATE.md").read_text(encoding="utf-8"), encoding="utf-8")
            self.assertEqual(len(check.registry(Path(d))[0]), 2)

    def test_one_spec_per_activity(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            (folder / "drafts").mkdir()
            (folder / "README.md").write_text("| Add a unit | `add-unit.md` |", encoding="utf-8")
            (folder / "add-unit.md").write_text(SPEC, encoding="utf-8")
            self.assertEqual(check.specs(folder), [])
            (folder / "drafts/add-unit.md").write_text("", encoding="utf-8")
            (folder / "drafts/new-unit.md").write_text("", encoding="utf-8")
            self.assertEqual(len(check.specs(folder)), 2)

    def test_gaps_in_a_spec(self):
        self.assertEqual(check.gaps(SPEC), [])
        for old, new, gap in (
            ("Version: 1", "Version: draft", "'Version' must be a number"),
            ("build 123", "not tested", "'Tested on' must name a game build"),
            ("## Check", "## Steps", "the sections must be Rules and Check"),
            ("1. Add", "Add", "no numbered rules"),
            ("a new unit", "<unit>", "template text in <...> is still there"),
            ("Both units", "\n" * 30 + "Both units", "longer than 30 lines, so keep only what prevents a collision"),
        ):
            self.assertIn(old, SPEC)
            self.assertEqual(check.gaps(SPEC.replace(old, new)), [gap])

    def test_votes(self):
        def tally(*reviews, days=7):
            return check.tally(reviews, "author", "new", days)
        a, b = ("a", "APPROVED", "new"), ("b", "APPROVED", "new")
        self.assertEqual(tally(a, b), [])
        self.assertEqual(tally(a, b, ("b", "COMMENTED", "new")), [])
        self.assertEqual(tally(a, b, days=6), ["open for 6 of 7 days"])
        for other in (a, ("author", "APPROVED", "new"), ("b", "APPROVED", "old"), ("b", "DISMISSED", "new")):
            self.assertEqual(tally(a, other), ["1 of 2 votes for the newest commit"], other)
        self.assertEqual(tally(a, b, ("c", "CHANGES_REQUESTED", "old")), ["c has an open objection"])
        self.assertEqual(tally(a, ("b", "CHANGES_REQUESTED", "new"), b), [])

    def test_which_files_need_votes(self):
        for name, needs in (("specs/add-unit.md", True), ("specs/drafts/add-unit.md", False), ("specs/README.md", False),
                            ("specs/TEMPLATE.md", False), ("registry/a.md", False)):
            self.assertEqual(bool(check.ENSHRINED.fullmatch(name)), needs, name)

    def test_leaks(self):
        # Built from parts so that this file passes its own check.
        bad = ["C:" + r"\Users\sam\log.txt", "c:/us" + "ers/sam", "/ho" + "me/sam/x", "sam" + "@mail.com", "ghp" + "_" + "a" * 36]
        for text in bad:
            self.assertEqual(len(check.leaks(text, "post")), 1, text)
        for text in [r"C:\Users\<name>", "1+me@users.noreply.github.com", "net.example.mymod", "github.com/users/x"]:
            self.assertEqual(check.leaks(text, "post"), [], text)

    def test_commit_addresses(self):
        self.assertTrue(check.SAFE_EMAIL.search("1+me@users.noreply.github.com"))
        self.assertFalse(check.SAFE_EMAIL.search("noreply" + "@github.com.example.net"))


if __name__ == "__main__":
    unittest.main()
