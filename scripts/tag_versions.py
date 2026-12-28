#!/usr/bin/env python3
"""Make the version tags that main lacks, v<VERSION> on the commit that changed VERSION.

    python3 -I scripts/tag_versions.py [--dry-run]

Run in a checkout of main with its whole history and its tags. A version counts
once main itself has carried it. A tag that exists is never moved. Each new tag
is pushed to origin by itself. Standard library only.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys

VERSION = re.compile(r"^\d+\.\d+\.\d+$")


def git(*args: str, check: bool = True) -> str | None:
    result = subprocess.run(["git", *args], capture_output=True, text=True)
    if result.returncode == 0:
        return result.stdout.strip()
    print(f"tag: git {' '.join(args[:2])}: {result.stderr.strip()}", file=sys.stderr)
    if check:
        sys.exit(2)
    return None


def version_at(commit: str) -> str | None:
    text = git("show", f"{commit}:VERSION", check=False)
    return text if text and VERSION.match(text) else None


def missing() -> list[tuple[str, str]]:
    carried = {version_at(c) for c in git("log", "--first-parent", "--format=%H", "HEAD", "--", "VERSION").split()}
    taken = set(git("tag", "--list", "v*").split())
    changed = git("log", "--full-history", "--no-merges", "--topo-order", "--reverse", "--diff-filter=M",
                  "--format=%H", "HEAD", "--", "VERSION").split()
    found = []
    for commit in changed:
        version = version_at(commit)
        if version and version in carried and f"v{version}" not in taken:
            taken.add(f"v{version}")
            found.append((f"v{version}", commit))
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    refused = []
    found = missing()
    for tag, commit in found:
        print(f"tag: {tag} at {commit}")
        if args.dry_run:
            continue
        git("tag", tag, commit)
        if git("push", "origin", f"refs/tags/{tag}", check=False) is None:
            refused.append((tag, commit))
    if not found:
        print("tag: every version on main has its tag")
    if refused:
        print("tag: not pushed. By hand, in a clone:")
        for tag, commit in refused:
            print(f"    git tag {tag} {commit} && git push origin {tag}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
