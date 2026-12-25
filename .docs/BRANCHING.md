# Branching and releases

formai-templates is maintained by the owner, agents working on their behalf, and formadaptor's bot, which proposes collections. The model is light: one release branch, short work branches, everything through a pull request.

## The branches

```
main ──●──────────●──────────●─────── always publishable; FormPortal reads index.json from it; tagged v*.*.*
        \        / (merge commit)
         feat/[topic], fix/[topic], docs/[topic], chore/[topic], bot/formadaptor-[hash]
```

| Branch | Role | Rules |
| --- | --- | --- |
| `main` | The release branch, and the published data | The `check` workflow must pass. No force-push. Every merge is live for FormPortal at once |
| `feat/[topic]`, `fix/[topic]` | Scripts, `sources.json`, the index format | Branch from `main`, pull request back to `main` |
| `docs/[topic]` | README, LICENSES, HASHOUT, this wiki | Branch from `main`, pull request back to `main` |
| `chore/[topic]` | Releases, housekeeping | Branch from `main`, pull request back to `main` |
| bot/formadaptor-[hash] | formadaptor's proposed collections (`chore(family): ...`) | Made by formadaptor only; reviewed and merged like any other pull request |

## Workflow

1. `git switch main && git pull`, then `git switch -c fix/[topic]`.
2. Commit with Conventional Commits naming the area, for example `feat(collect): ...`, `fix(index): ...`, `docs(readme): ...`. Every commit has one author and committer, `nodemode-ai <mackin@nodemode.ai>`, with no attribution trailer and no emoji.
3. A series that releases ends with `chore(release): X.Y.Z`, which changes `VERSION` and `CHANGELOG.md`.
4. Open a pull request into `main`. The owner merges it with a **merge commit** through `fpush`. Never squash and never rebase-merge.

## Versions and tags

Semver, written with dots: `VERSION` holds `0.3.0`, the tag is `v0.3.0`. Tags are `v` then three dot-separated integers, never underscores or hyphens. Tags live on `main` only and are never moved or replaced, because FormPublisher pins one (`v0.2.0`) and reads its files from it.

`.github/workflows/tags.yml` makes them: after every push to `main` it runs `scripts/tag_versions.py`, which tags each commit that changed `VERSION` to a number `main` has carried and has no tag yet. GitHub can refuse such a push from a workflow when the tagged commit's workflow files differ from those on `main`; the run then fails and prints the command to run by hand.

## Wiki

The wiki is edited only in `.docs/wiki/`, never in the GitHub wiki UI; `.github/workflows/wiki.yml` publishes the folder when it changes on `main`. The GitHub wiki must have one page created by hand once before the first publish.

## GitHub settings

- Default branch: `main`.
- `main`: require a pull request, require the `check` status check, block force pushes and deletions.
