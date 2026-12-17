# Architecture

formai-templates is a small pipeline with three stages, each a script, and one output that other repositories read. Nothing here runs on a schedule: formadaptor starts a collection after the family's releases, and the apps fetch the result from GitHub when a person asks.

## The pipeline

```
app repository at its release tag
        |
        |  sources.json says which paths are templates and demos
        v
scripts/collect.py      copies LICENSE, credits and items into a staged apps/,
        |               writes one app.json per app
        v
scripts/build_index.py  reads every apps/[app id]/app.json, hashes each file,
        |               writes index.json
        v
scripts/check.py        fails when index.json and the files disagree,
        |               or a file is unfit to publish
        v
pull request (formadaptor's bot/formadaptor-* branch), the check workflow, owner review, merge to main
        |
        v
raw.githubusercontent.com/nodemode-dev/formai-templates/main/index.json   read by FormPortal
raw.githubusercontent.com/nodemode-dev/formai-templates/v0.2.0/...        read by FormPublisher
```

1. **Collect.** `scripts/collect.py` takes a folder of app checkouts. For each app in `sources.json` it finds the checkout, settles the version, copies the app's `LICENSE`, any `extra` licence files and its credits files, then matches each pattern's globs and copies each match (a folder becomes one deterministic `.zip`). It writes `apps/[app id]/app.json` with what it read. All of this happens in a temporary copy of the repository; the live `apps/` is replaced only at the end, and only when something changed ([[Collection]]).
2. **Index.** `scripts/build_index.py` turns the `app.json` files into `index.json`: one entry per app, one item per file with its path, size and SHA-256, preview hashes, and the Android fields when the app has an Android block ([[Data-Formats]]).
3. **Check.** `scripts/check.py` reads only `index.json` and `apps/`, and fails on any disagreement, oversize file, missing licence, emoji or personal path ([[Checks]]).
4. **Publish.** There is no release artifact. Merging to main is publishing: FormPortal reads `index.json` from main. FormPublisher pins a tag ([[How-Apps-Use-It]]).

## Top-level folders and files

| Path | What it is |
| --- | --- |
| `apps/` | One folder per app id: templates, demos and previews folders (previews only where the app ships pictures), `LICENSE`, optional `LICENSE-*` and `CREDITS.md`, and `app.json` |
| `index.json` | The one file the apps read: every item, its size and SHA-256 |
| `sources.json` | Per app: repository, licence, credits files, `extra` files and the patterns for templates and demos; its `notes` field documents every field |
| `scripts/collect.py` | Stage 1, copies from the app checkouts |
| `scripts/build_index.py` | Stage 2, writes `index.json`; `--table` prints the README table |
| `scripts/check.py` | Stage 3, the check CI runs |
| `scripts/family.spec.json` | formadaptor's family spec, kept byte for byte as the last collection used it |
| `.github/workflows/check.yml` | Runs `scripts/check.py` on pull requests and pushes to main |
| `.github/workflows/wiki.yml` | Publishes `.docs/wiki/` to the GitHub wiki |
| `VERSION` | The repository's version, `0.3.0` on this branch |
| `CHANGELOG.md`, `HASHOUT_LOG.md` | What changed per version, and why decisions were made |
| `README.md`, `CONTRIBUTING.md`, `LICENSES.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md` | The public documents |

## Design choices that shape everything

- **A copy, never a source.** No file under `apps/` is edited by hand. A wrong template is fixed in its app and arrives with the app's next release.
- **Same input, same bytes.** Zips have sorted entries, fixed 1980 times and fixed permissions; media files are stored, text is deflated at level 9. Two runs on the same checkouts give the same files, so a formadaptor proposal only shows real changes. Only `generated` in `index.json` differs between runs.
- **Standard library, no network.** The scripts can run in CI with read-only permissions and no secrets, and on any machine with Python.
- **The reader verifies.** Every item carries its byte count and SHA-256; FormPortal and FormPublisher keep a download only when both match.

## Related

[[Collection]] · [[Data-Formats]] · [[Checks]] · [[How-Apps-Use-It]]
