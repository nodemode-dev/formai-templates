# formai-templates

formai-templates gathers every public Form app's templates and demos in one repository, so that FormPortal (and FormPublisher, for FormWeb's site templates) can offer them per app as an optional download. It is a copy, not a source: each file is copied from its app's own repository at a release, keeps that app's licence and credits, and is listed in `index.json` with its size and SHA-256 so a reader can refuse a file that does not match. Three standard-library Python scripts do the work: `scripts/collect.py` copies, `scripts/build_index.py` writes the index, `scripts/check.py` fails when the index and the files disagree. formadaptor runs the collection after the family's releases and proposes the result as a pull request. The repository has no app, no window and no build, so it has no user manual.

**Current version:** v0.3.0 (from `VERSION`) · **Stack:** Python 3 standard library, JSON, GitHub Actions · **Platforms:** none of its own; the files are read by FormPortal and FormPublisher on macOS, Windows, Linux and Android, over `raw.githubusercontent.com`

## Status at a glance

| Area | State |
| --- | --- |
| Collection, index and check (`scripts/`) | Stable. `python3 -I scripts/check.py` passes on main: 419 items in 22 apps |
| The `check` workflow | Stable, runs on every pull request and push to main |
| formadaptor's proposals (`bot/formadaptor-*` branches) | Working. The newest merged one (FormPortal 0.80.0 and 43 more) moved `index.json` and the spec copy to registry 0.34.1 |
| Android fields in the index (`android`, `android_note`) | **Built, not yet in the data.** The scripts read and check them, but the spec copy in `scripts/family.spec.json` carries no per-app `android` block yet, so today's `index.json` has neither field ([[Data-Formats]]) |
| The README's app table | **Stale.** It still lists the versions of the 0.3.0 run from local checkouts; `index.json` holds the release versions of the newest formadaptor run. `python3 -I scripts/build_index.py --table` prints the current table |
| FormSculpt, FormREC | Not gathered (FormSculpt left out for now, FormREC's repository is private) |
| A templates folder for apps with none (FormNET, Form.md, FormSocial and others) | Not built, by design: only an app's own templates folder is gathered |

## Where to go

| Page | What it covers |
| --- | --- |
| [[Getting-Started]] | What to install, how to run the three scripts locally |
| [[Architecture]] | The pipeline from an app's release to a file in FormPortal, and the top-level folders |
| [[Collection]] | `scripts/collect.py`: checkouts, versions, patterns, zips, the staged run and `--check` |
| [[Data-Formats]] | `index.json`, `sources.json`, each app's `app.json`, and the family spec copy |
| [[Checks]] | `scripts/check.py` and the `check` workflow, rule by rule |
| [[How-Apps-Use-It]] | FormPortal, FormPublisher and formadaptor, and which address each one reads |
| [[Changing-It-Safely]] | Adding an app, changing a pattern, changing the index format |
| [[Development-Workflow]] | Conventions, CI, pull requests and the release |
| [[Troubleshooting]] | Real failures from the CHANGELOG and HASHOUT log, with fixes |

The branch model is in `.docs/BRANCHING.md`. Contribution rules are in `CONTRIBUTING.md`, licences in `LICENSES.md`, and the reasons behind decisions in `HASHOUT_LOG.md`.

## Editing this wiki

The source of truth is `.docs/wiki/` in this repository. Edit pages there on a `docs/*` branch and merge them through a pull request like any other change. The `wiki` workflow (`.github/workflows/wiki.yml`) publishes the folder to the GitHub wiki on every push to main that touches `.docs/wiki/`, and can be run by hand. Direct edits in the GitHub wiki UI are overwritten at the next publish, so keep changes in the repository. The GitHub wiki must have one page created by hand once before the first publish; until then the workflow stops and says so.

Changing a script's behaviour or a data format means updating its page in the same pull request.

Formatting rules for every page: no emoji anywhere, no em dash (use an interpunct `·`, a comma, a colon or parentheses), versions written `v1.2.3` with dots, times in US Eastern.
