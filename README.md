# formai-templates

Every public Form app's templates and demos, gathered in one place, so that FormPortal can offer them per app as an
optional download. Each file is a copy of what the app ships in its own repository at its newest release, under that
app's own licence. FormSculpt's are not gathered for now. Where the family spec says whether an app has an Android
build, each item also says whether it opens there, so FormPortal and the apps can show it ([Android](#android)).

## What is here

| App | Templates | Demos | Size |
| --- | ---: | ---: | ---: |
| FormAT | 0 | 3 | 745 KB |
| FormCel | 9 | 1 | 9.0 MB |
| FormChem | 11 | 0 | 75 KB |
| FormCite | 51 | 0 | 1.2 MB |
| FormCut | 0 | 4 | 72.4 MB |
| FormDesign | 71 | 0 | 529 KB |
| FormEncoder | 0 | 3 | 35.3 MB |
| form.ext | 36 | 13 | 417 KB |
| FormFabric | 0 | 4 | 1.7 MB |
| FormLedger | 48 | 0 | 30 KB |
| FormLit | 0 | 3 | 14.9 MB |
| FormPDF | 0 | 3 | 2.4 MB |
| FormPromo | 76 | 0 | 1.0 MB |
| FormRef | 0 | 3 | 3.8 MB |
| FormShot | 2 | 0 | 24 KB |
| FormDeck | 0 | 2 | 2.6 MB |
| FormSubstrate | 5 | 0 | 6 KB |
| FormTxt | 0 | 3 | 62 KB |
| FormVFX | 1 | 3 | 12.3 MB |
| FormVis | 0 | 3 | 3.5 MB |
| FormWav | 0 | 3 | 7.8 MB |
| FormWeb | 50 | 8 | 14.2 MB |
| **All 22 apps** | **360** | **59** | **183.9 MB** |

The version each app's files were gathered at is in `index.json`.

Some files hold many: FormCel's nine template files hold 90 workbook templates and its demo file three demos,
FormChem's eleven template files hold 271 structures, and FormVFX's text animators file holds 169 presets.
`python3 -I scripts/build_index.py --table` prints this table.

Apps with no templates folder of their own are not listed; the CHANGELOG names them for each version. FormREC has
one and is not gathered yet.

```text
index.json                      every file, its size and SHA-256 (below)
sources.json                    per app: its repository, licence, credits and which paths are templates or demos
apps/[app id]/templates/        one file per template; a template that is a folder is one .zip of it
apps/[app id]/demos/            the same for demos
apps/[app id]/previews/         a picture, only where the app itself ships one for that item
apps/[app id]/LICENSE           the app's own licence (LICENSE-* beside it for parts under another one)
apps/[app id]/CREDITS.md        the app's own credits for third-party material, where there is any
apps/[app id]/app.json          what scripts/collect.py read from the app, for scripts/build_index.py
scripts/                        collect.py, build_index.py, check.py
```

`[app id]` is the app's id in the family catalogue (`formslide` for FormDeck, `formext` for form.ext, `format` for
FormAT).

## How FormPortal uses it

FormPortal's Stock & templates page has a section per app, each closed until you open it. Nothing is fetched until
you ask: the page first says what this is and offers one button to get the list. Then it reads `index.json` from
`https://raw.githubusercontent.com/nodemode-dev/formai-templates/main/index.json`, a plain request to GitHub with no
account. A file is downloaded only when you press its Download (or an app's Download all), from the same place, and
FormPortal keeps it only when its size and SHA-256 match the index. A mismatch keeps nothing.

`index.json`:

```json
{
  "format": "formai-templates",
  "format_version": 1,
  "generated": "2026-11-22T02:04:32Z",
  "apps": [
    { "id": "formweb", "name": "FormWeb", "licence": "Apache-2.0", "version": "0.28.0",
      "android": { "available": true, "min_sdk": 34, "form_factors": ["desktop", "tablet", "phone"] },
      "items": [
        { "id": "formweb/demos/wenlow-type-day", "kind": "demo", "name": "Wenlow Type Day",
          "description": "A one-day conference with a programme, speakers from the CMS, ...",
          "path": "apps/formweb/demos/wenlow-type-day.fweb", "bytes": 702960, "sha256": "64 hex characters",
          "licence": "Apache-2.0; OFL-1.1 (fonts)", "credit": "...", "type": "event",
          "preview": "apps/formweb/previews/wenlow-type-day.webp", "preview_sha256": "64 hex characters",
          "android": true }
      ] }
  ]
}
```

`kind` is `template` or `demo`. `path` always names one file under `apps/`. `name` and `description` come from the
template's own metadata where it has them, otherwise the name is its file name in title case and the description is
empty. `licence` and `credit` are the item's own: its metadata's where it gives them, otherwise those its pattern in
`sources.json` gives. `type` is present only when the metadata names the kind of site: `business`, `portfolio`,
`blog`, `event` or `shop` (FormWeb's demos have it). `preview` is present only when the app ships a picture for that
item, and then `preview_sha256` is the SHA-256 of that picture. Both fields came in 0.2.0 and leave `format_version` at
1: a reader that does not know them ignores them. Apps are sorted by id, items by kind, then name. `generated` (a
timestamp for machines) is the only field that changes between two runs on the same files.

### Android

An app's `android` is its Android block from the family spec (below): `available`, `min_sdk` and `form_factors`.
Each of its items then has `android`, `true` when it opens in the Android app, and `false` when the app has no
Android build or the item needs a feature the app has on the desktop only. `android_note` says why it does not open,
or, for an item that opens, what does not work there (FormPromo's film export, say, or FormSubstrate's agent steps,
which need Claude Code through Termux). FormPortal and the apps show the note beside the item. An app collected from
a spec without the block has neither field, nor do its items: a reader then knows nothing about Android for it, and
the index stays as it was before 0.3.0. Both fields leave `format_version` at 1. The files here now were gathered
without a spec, from each app's newest release on 2026-12-25, so no item carries the fields yet; the next collection
formadaptor proposes brings them.

## How a template gets here

A template or demo ships in its app's repository first. After the app publishes a release, formadaptor runs
`scripts/collect.py` against that release and proposes the copy here as a pull request; the `check` workflow runs
`scripts/check.py` on it, and an owner reviews and merges. There are no direct uploads: a pull request that adds or
edits files under `apps/` by hand is closed ([CONTRIBUTING.md](CONTRIBUTING.md)). A new app is one entry in
`sources.json`.

```sh
# DIR holds one checkout per app at its released tag, named for its repository (DIR/formcut, DIR/form.ext, ...)
python3 -I scripts/collect.py --apps-root DIR [--family family.json] [--only formcut ...] [--check]
python3 -I scripts/build_index.py           # collect.py runs it; --table prints the table above
python3 -I scripts/check.py                 # fails when the index and the files disagree
```

All three use the Python standard library only and need no network. `collect.py` takes each app's version from the
family spec given with `--family`, from `DIR/releases.json`, or from the checkout's tag; it removes files that are no
longer in the source and writes each folder as a `.zip` with sorted entries and fixed times, so the same release
gives the same bytes. With `--family` it gathers only apps the spec lists as public with a release, and keeps the
spec it was run with at `scripts/family.spec.json`, rewritten only when the gathered files change. `--check` writes
nothing and names each file that would change. `check.py` fails when a file is missing, extra, of another size or
hash, outside `apps/` or without a licence, when a file is over 50 MB, when a text file (also inside a `.zip`)
holds an emoji or a path from a person's machine, or when the Android fields above disagree with each other.

The family spec may carry, per app, the fields formadaptor added in 0.5.0: `android`, `mcp`, `skills`, `providers`,
`assistant`, `menus`, `formslot`, and the agent dock's lists `agents.desktop` and `agents.android` beside
`agents.mcp` and `agents.skills`. `collect.py` reads `android` and leaves the others as they are; an older spec,
without them, is read as before. A spec whose `android` block has no `true` or `false` `available` stops the run,
naming the app.

A pattern in `sources.json` can also take `meta_index` (one file in the app that describes many items, as FormCite's
`templates/index.json` does), `list_key` (the list to count when the file is an object, as FormChem's are),
`desktop_only` (what the item needs that only the desktop app has, so it does not open on Android) and
`android_note` (what does not work on Android although the item opens). The `notes` field at the top of
`sources.json` describes every field.

## Licences

This repository's own scripts, `sources.json` and `index.json` are under the Apache License 2.0 ([LICENSE](LICENSE)).
Each app's templates and demos stay under that app's own licence, whose file sits in its folder, and third-party
material in them keeps the credit and licence its app's credits file gives: [LICENSES.md](LICENSES.md) has the table.

[SECURITY.md](SECURITY.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ·
[CHANGELOG.md](CHANGELOG.md)
