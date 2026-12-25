"""Check the commons for name clashes between mods, gaps in specs, and private details.

python tools/check.py                         check the whole repo
python tools/check.py post.md                 check only this text for private details, before you post it
python tools/check.py specs/drafts/add-x.md   also list what this spec still needs before it can be enshrined
python tools/check.py --commits A..B          also check the names on these commits

Exit code 1 means an error. A warning does not fail the check.
"""
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_SPEC_LINES = 30
LEAKS = {
    "path with a user name": re.compile(r"(?i)(?:\b[a-z]:[\\/]+users|/home|(?<![\w.])/users)[\\/]+(?!<)[\w.-]+"),
    "email address": re.compile(r"[\w.+-]+@(?!users\.noreply\.github\.com|(?:[\w-]+\.)?example\.)[\w-]+\.[a-zA-Z]{2,}"),
    "key or token": re.compile(r"\bgh[pousr]_\w{20,}|\bgithub_pat_\w{20,}|\bsk-[\w-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY"),
}
SAFE_EMAIL = re.compile(r"(?:@users\.noreply\.github\.com|^noreply@github\.com)$")


def leaks(text, name):
    # Never print the match itself: check logs are public.
    return [f"{name}:{n}: {kind}" for n, line in enumerate(text.splitlines(), 1)
            for kind, pattern in LEAKS.items() if pattern.search(line)]


def ticked(text):
    return [t for t in re.findall(r"`([^`]+)`", text) if not t.startswith("<")]


def section(text, heading):
    found = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return found.group(1) if found else ""


def rows(text, heading):
    for line in section(text, heading).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if ticked(cells[0]):
            yield ticked(cells[0])[0], cells


def registry(folder):
    errors, warnings = [], []
    owned, skipped, values = defaultdict(set), defaultdict(set), defaultdict(set)
    for path in sorted(folder.glob("*.md")):
        if path.name == "TEMPLATE.md":
            continue
        text = path.read_text(encoding="utf-8")
        fields = {k: ticked(v) for k, v in re.findall(r"^- ([^:\n]+):(.*)$", text, re.M)}
        prefix = fields.get("Prefix", [])
        if len(prefix) != 1 or not re.fullmatch(r"[a-z0-9]+", prefix[0]):
            errors.append(f"{path.name}: needs one prefix of lower-case letters and digits, in backticks")
        if not re.search(r"^- Contact: [\w-]+$", text, re.M):
            errors.append(f"{path.name}: needs a GitHub account in 'Contact'")
        for kind in ("Prefix", "Plugin GUID", "Harmony IDs"):
            for name in fields.get(kind, []):
                owned[kind, name.lower()].add(path.name)
        for name, _ in rows(text, "Names and IDs without the prefix"):
            owned["ID", name.lower()].add(path.name)
        for name, cells in rows(text, "Patched game methods"):
            if len(cells) < 3 or cells[2].lower() != "no":
                skipped[name].add(path.name)
        for name, _ in rows(text, "Changed game values and files"):
            values[name].add(path.name)
    for (kind, name), files in owned.items():
        if len(files) > 1:
            errors.append(f"{kind} {name} is claimed by {', '.join(sorted(files))}")
    for what, found in (("can skip", skipped), ("change", values)):
        warnings += [f"{', '.join(sorted(f))} all {what} {name}" for name, f in found.items() if len(f) > 1]
    return errors, warnings


def gaps(text):
    """What still keeps this spec from being enshrined."""
    found = []
    if not re.search(r"^- Version: [1-9]\d*$", text, re.M):
        found.append("'Version' must be a number")
    if not re.search(r"^- Tested on: (?!not tested).*\d", text, re.M):
        found.append("'Tested on' must name a game build")
    if re.findall(r"^## (.+)$", text, re.M) != ["Rules", "Check"]:
        found.append("the sections must be Rules and Check")
    if not re.search(r"^1\. ", section(text, "Rules"), re.M):
        found.append("no numbered rules")
    if len(text.splitlines()) > MAX_SPEC_LINES:
        found.append(f"longer than {MAX_SPEC_LINES} lines, so keep only what prevents a collision")
    if re.search(r"<[A-Za-z][^<>\n]*>", re.sub(r"`[^`\n]+`", "", text)):
        found.append("template text in <...> is still there")
    return found


def is_spec(path):
    return path.parent.name in ("specs", "drafts") and path.suffix == ".md" and path.name not in ("README.md", "TEMPLATE.md")


def specs(folder):
    listed = set(re.findall(r"`([\w-]+\.md)`", (folder / "README.md").read_text(encoding="utf-8")))
    enshrined = {p.name: p for p in folder.glob("*.md") if p.name not in ("README.md", "TEMPLATE.md")}
    drafts = {p.name for p in (folder / "drafts").glob("*.md")}
    errors = [f"{n}: not in the list in specs/README.md" for n in sorted((drafts | set(enshrined)) - listed)]
    errors += [f"{n}: already enshrined, so change specs/{n} instead of adding a draft" for n in sorted(drafts & set(enshrined))]
    return errors + [f"{n}: {g}" for n, p in sorted(enshrined.items()) for g in gaps(p.read_text(encoding="utf-8"))]


def commits(span):
    log = subprocess.run(["git", "log", "--format=%h %ae %ce", span], cwd=ROOT, capture_output=True, text=True, check=True)
    return [f"commit {h}: use a GitHub noreply address" for h, *mails in map(str.split, log.stdout.splitlines())
            if len(mails) != 2 or not all(SAFE_EMAIL.search(m) for m in mails)]


def main(args):
    errors, warnings = [], []
    if args[:1] == ["--commits"]:
        errors += commits(args[1])
        args = args[2:]
    if args:
        files = [Path(a).resolve() for a in args]
        warnings += [f"{p.name}: {g}" for p in files if is_spec(p) for g in gaps(p.read_text(encoding="utf-8"))]
    else:
        files = [p for p in ROOT.rglob("*") if p.is_file() and not {".git", "__pycache__"} & set(p.parts)]
        clashes, warnings = registry(ROOT / "registry")
        errors += clashes + specs(ROOT / "specs")
    for path in files:
        errors += leaks(path.read_text(encoding="utf-8", errors="replace"), path.name)
    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("error:", e)
    print("failed" if errors else "ok")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
