#!/usr/bin/env python3
"""Synchronize and verify the project and marketplace skill packages."""
import argparse
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
NAME = "oci-architect-exam-tutor"
TARGETS = (
    ROOT / ".claude" / "skills" / NAME,
    ROOT / "skills" / NAME,
    ROOT / "directory" / NAME / "skills" / NAME,
)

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
        return int(any(stale or changed for _, stale, changed in plans))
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
    return 0

if __name__ == "__main__":
    sys.exit(main())
