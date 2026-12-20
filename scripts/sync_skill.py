#!/usr/bin/env python3
"""Synchronize and verify the project and marketplace skill packages."""
import argparse
import json
import re
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
NAME = "oci-architect-exam-tutor"
TARGETS = (
    ROOT / ".claude" / "skills" / NAME,
    ROOT / "skills" / NAME,
)


# The public Directory edition is independently edited: do not copy the
# general-purpose Markdown (with external citations and shell examples) into it.
DIRECTORY = ROOT / "directory" / NAME
DIRECTORY_SKILL = DIRECTORY / "skills" / NAME
UNSAFE_TEXT = re.compile(
    r"https?://|www\.|[\w.-]+\.(?:com|org|net|io|ai|dev|edu)\b"
    r"|\b(?:\d{1,3}\.){3}\d{1,3}\b"
    r"|\b(?:curl|wget|npm|npx|pip install|git clone|sudo|powershell|SessionStart|CLAUDE\.md|window\.top)\b"
    r"|--allowedTools|\.mcp\.json|\$\{|\$[A-Z_]+|&#\d+;"
    r"|\b(?:df|du|lsblk|lsof|free|ls)\s+[-+]\w",
    re.IGNORECASE,
)
QUESTION = re.compile(r"^### ([SXHV]\d+)\b", re.MULTILINE)
KEY = re.compile(r"^(?:Key:|\*\*Answer:\*\*) ([A-F](?:[ ,]+[A-F])*)", re.MULTILINE)
FLASHCARD = re.compile(r"^\| (F\d+) \|", re.MULTILINE)

def check_directory(paths):
    errors = []
    general_manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    directory_manifest = json.loads((DIRECTORY / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    if not general_manifest.get("version") or general_manifest["version"] != directory_manifest.get("version"):
        errors.append("The general-purpose and Directory plugin versions must match")
    # The Directory edition has its own references, but shares the setup rules.
    canonical = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    bundled = (DIRECTORY_SKILL / "SKILL.md").read_text(encoding="utf-8")
    menu = "Choose a difficulty for every new question session"
    for title in ("Start and exit the tutor", "Study commands", "Professional practice preview", "English-only output", menu):
        heading = "## " + title + "\n"
        source = canonical.partition(heading)[2].split("\n## ", 1)[0].strip()
        target = bundled.partition(heading)[2].split("\n## ", 1)[0].strip()
        if not source or source != target:
            errors.append(f"Missing or inconsistent tutor section: {title}")
        if title == menu:
            modes = re.findall(r"^\d+\. \*\*(\w+) \(", source, re.MULTILINE)
            if modes != ["Easy", "Medium", "Exam", "Hard", "Adaptive"]:
                errors.append("Unexpected difficulty menu")

    actual = {p.relative_to(DIRECTORY_SKILL)
              for p in DIRECTORY_SKILL.rglob("*") if p.is_file()}
    if actual != set(paths):
        errors.append("Directory study file set differs from the canonical study file set")
    allowed = {DIRECTORY / "README.md", DIRECTORY / "PRIVACY.md",
               DIRECTORY / "LICENSE", DIRECTORY / ".claude-plugin" / "plugin.json",
               DIRECTORY / ".claude-plugin" / "icon.png",
               *(DIRECTORY_SKILL / p for p in paths)}
    actual_bundle = {p for p in DIRECTORY.rglob("*") if p.is_file()}
    if actual_bundle != allowed:
        errors.append("Directory package contains missing or unexpected files")
    for path in sorted(actual_bundle & allowed):
        if path.name == "icon.png":
            continue
        content = path.read_text(encoding="utf-8")
        if path.name == "plugin.json":
            manifest = json.loads(content)
            # The policy explicitly permits URLs in manifest link fields.
            for field in ("homepage", "repository", "privacyPolicyUrl",
                          "supportUrl", "documentationUrl"):
                manifest.pop(field, None)
            content = json.dumps(manifest)
        for lineno, line in enumerate(content.splitlines(), 1):
            if UNSAFE_TEXT.search(line):
                errors.append(f"Directory text requires review: {path.relative_to(ROOT)}:{lineno}")
        if path.is_relative_to(DIRECTORY_SKILL):
            relative = path.relative_to(DIRECTORY_SKILL)
            original = (ROOT / relative).read_text(encoding="utf-8")
            for pattern in (QUESTION, KEY, FLASHCARD):
                if pattern.findall(original) != pattern.findall(content):
                    errors.append(f"Directory question IDs or answer keys differ: {relative}")
    for error in errors:
        print(error, file=sys.stderr)
    return not errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify without changing files")
    args = parser.parse_args()
    paths = [Path("SKILL.md"), *sorted(p.relative_to(ROOT) for p in
             (ROOT / "references").rglob("*.md") if p.is_file())]
    if len(paths) == 1:
        parser.error("No reference Markdown files found")
    expected = set(paths)
    plans = []
    for target in TARGETS:
        actual = {p.relative_to(target) for p in target.rglob("*") if p.is_file()}
        stale = actual - expected
        changed = [p for p in paths if not (target / p).is_file()
                   or (ROOT / p).read_bytes() != (target / p).read_bytes()]
        plans.append((target, stale, changed))
    if args.check:
        for target, stale, changed in plans:
            for p in sorted(stale | set(changed)):
                print(f"Out of sync: {(target / p).relative_to(ROOT)}", file=sys.stderr)
        return int(not check_directory(paths) or any(stale or changed for _, stale, changed in plans))
    if any(stale for _, stale, _ in plans):
        for target, stale, _ in plans:
            for p in sorted(stale):
                print(f"Unexpected file: {(target / p).relative_to(ROOT)}", file=sys.stderr)
        return 1
    for target, _, changed in plans:
        for p in changed:
            dest = target / p
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / p, dest)
        print(f"{target.relative_to(ROOT)}: {len(paths)} files, {len(changed)} updated")
    return 0 if check_directory(paths) else 1

if __name__ == "__main__":
    sys.exit(main())
