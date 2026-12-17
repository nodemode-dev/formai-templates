# Getting Started

formai-templates has nothing to install and nothing to build. The three scripts in `scripts/` use the Python standard library only and make no network request. There is no desktop app, no Android APK and no release download: the files are read straight from GitHub by the apps ([[How-Apps-Use-It]]).

## What you need

| Need | Why |
| --- | --- |
| Python 3 | The `check` workflow uses Python 3.12; that is the version the scripts are checked with |
| Git | To clone this repository and, for a collection, the app repositories |
| About 200 MB of disk | `apps/` holds 183.9 MB of templates and demos |

The commands are the same on macOS, Linux and Windows. On Windows, use `py -3` in place of `python3` if `python3` is not on the path. Always pass `-I` (isolated mode), as CI and formadaptor do, so nothing from the current folder or the environment is imported.

## Check the repository

```sh
git clone https://github.com/nodemode-dev/formai-templates.git
cd formai-templates
python3 -I scripts/check.py
```

On a good tree it prints one line, `check: 419 items in 22 apps match their files`, and exits 0. Any problem is one line each and exit 1 ([[Checks]]).

## Print the app table

```sh
python3 -I scripts/build_index.py --table
```

This builds the index in memory from each `apps/[app id]/app.json` and prints the per-app table of versions, template and demo counts and sizes. It is the table the README should show.

## Run a collection

A collection needs one checkout per app, at the app's released tag, in one folder, each named for its repository (`formcut`, `form.ext`, `formAT`, and so on; the letter case of the folder does not matter since v0.2.1). formadaptor keeps these in a folder named formai-templates-apps beside this repository (as its targets.json entry for formai-templates says).

```sh
python3 -I scripts/collect.py --apps-root ../formai-templates-apps --check
python3 -I scripts/collect.py --apps-root ../formai-templates-apps --family family.json
python3 -I scripts/collect.py --apps-root ../formai-templates-apps --only formweb formcel
```

- `--check` writes nothing and prints each file a run would change (exit 1 when any would).
- `--family` names a family spec. Only apps it lists as public with a release are collected, their versions come from it, and it is kept as `scripts/family.spec.json` when the files change.
- `--only` limits the run to some app ids; with it, other apps' folders are left alone.

Without `--family`, each app's version comes from a releases.json file in the apps folder, or from `git describe --tags --exact-match` in its checkout. A checkout on an untagged commit with neither stops the run ([[Troubleshooting]]).

## Related

[[Collection]] · [[Checks]] · [[Development-Workflow]]
