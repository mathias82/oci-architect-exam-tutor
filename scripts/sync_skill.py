#!/usr/bin/env python3
"""Synchronize and verify the portable Copilot/Claude project skill."""
import argparse
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / ".claude" / "skills" / "oci-architect-exam-tutor"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify without changing files")
    args = parser.parse_args()
    paths = [Path("SKILL.md"), *sorted(p.relative_to(ROOT) for p in
             (ROOT / "references").rglob("*.md") if p.is_file())]
    if len(paths) == 1:
        parser.error("No reference Markdown files found")
    expected = set(paths)
    actual = {p.relative_to(TARGET) for p in TARGET.rglob("*") if p.is_file()}
    stale = actual - expected
    changed = [p for p in paths if not (TARGET / p).is_file()
               or (ROOT / p).read_bytes() != (TARGET / p).read_bytes()]
    if args.check:
        for p in sorted(stale | set(changed)):
            print(f"Out of sync: {p}", file=sys.stderr)
        return 1 if stale or changed else 0
    # Do not silently remove unexpected files; report them for review.
    if stale:
        for p in sorted(stale):
            print(f"Unexpected file: {p}", file=sys.stderr)
        return 1
    for p in changed:
        dest = TARGET / p
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / p, dest)
    print(f"Shared skill: {len(paths)} files, {len(changed)} updated")
    return 0

if __name__ == "__main__":
    sys.exit(main())
