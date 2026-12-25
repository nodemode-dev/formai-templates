# Development Workflow

How changes reach main and how a version is released. The branch model and tag format are in `.docs/BRANCHING.md`; how to make each kind of change is on [[Changing-It-Safely]].

## Conventions

- **Read first.** `README.md`, `CONTRIBUTING.md` and `HASHOUT_LOG.md`, which records why things are the way they are (the spec copy, where Android answers come from, which apps were left out).
- **No comments in code.** The scripts carry a module docstring that documents usage and almost no comments; reasons go in `HASHOUT_LOG.md`, each entry with `refers-to`, the version and a date in US Eastern time.
- **Surgical edits.** Hand-made changes, one region at a time; no scripted rewriting of files. Files under `apps/` are only ever written by `scripts/collect.py`.
- **Versions with dots.** `v0.3.0` in tags and prose; the version file holds `0.3.0`.
- **Commits.** Conventional Commits, one author and committer, `nodemode-ai <mackin@nodemode.ai>`, no attribution trailer, no emoji. formadaptor's proposals are `chore(family): ...` commits on `bot/formadaptor-*` branches.
- **No emoji anywhere and no em dash in markdown.** `scripts/check.py` enforces the emoji part for every text file.
- **Tests.** There is no test suite; `scripts/check.py` is the gate. Tests are added only when the owner asks.

## What CI checks

| Workflow | When | What |
| --- | --- | --- |
| `.github/workflows/check.yml` (`check`) | Every pull request and every push to main | `python3 -I scripts/check.py` on Python 3.12, with read-only permissions, the report in the run summary ([[Checks]]) |
| `.github/workflows/wiki.yml` (`wiki`) | A push to main that touches `.docs/wiki/`, or by hand | Publishes `.docs/wiki/` to the GitHub wiki |
| `.github/workflows/tags.yml` (`tags`) | Every push to main, or by hand | Makes the missing version tags with `scripts/tag_versions.py`; the only job that may write is this one |

## Pull requests

Branch from main (`feat/[topic]`, `fix/[topic]`, `docs/[topic]`, `chore/[topic]`), open a pull request into main, and let the `check` workflow pass. The owner merges with a **merge commit** through `fpush`, never squashed, so each commit and its signature stay. `@nodemode-ai` or `@gbarnai` reviews (`CONTRIBUTING.md`).

## Releasing

formai-templates has no build and no binaries, so formcompiler and `formai-build` do not release it: there is no `compile_v` branch, no desktop build and no Android extra for this repository. A release is a version bump, a CHANGELOG section and a tag.

1. Land the changes on main through pull requests.
2. Write the version's section at the top of `CHANGELOG.md`: what was gathered, what was not and why, and any change to the index fields.
3. The release commit, `chore(release): X.Y.Z`, is the last commit of its pull request. The v0.3.0 release commit (`git show --stat 615344f`) changed exactly two version sites: `VERSION` and `CHANGELOG.md`. Those are the only ones.
4. After the merge, the `tags` workflow puts `vX.Y.Z` on the release commit. If GitHub refuses its push, the run fails and prints the command for the owner. A tag is never replaced: FormPublisher reads a pinned tag (`v0.2.0` today).

formadaptor's `chore(family)` merges are not releases. They change `apps/`, `index.json` and the spec copy, which FormPortal reads from main at once, without moving `VERSION`.

## Related

[[Changing-It-Safely]] · [[Troubleshooting]] · [[Checks]]
