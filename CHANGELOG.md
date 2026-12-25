# Changelog

## 0.3.1 (2026-12-25)

- A collection keeps a zip whose names and contents did not change, so another machine's compression library no
  longer changes downloads.
- Every app's files were gathered again at its newest published release. The items and their sizes are unchanged; one
  FormFabric preview picture is new.
- The 21 demos that hold only footage, pictures or sound say so.
- A `tags` workflow puts the missing version tags on main after each push, and never moves one.
- The README's app table no longer repeats versions; `index.json` holds them.
- The files were gathered without a family spec, so no item carries the Android field yet. The README says so, and
  SECURITY.md says that a version tag keeps its files.

## 0.3.0 (2026-12-14)

- Six more apps, each with a templates folder of its own: FormChem 0.16.0 (11 structure libraries, 271
  structures), FormCite 0.18.0 (41 citation styles and 10 library starters), FormLedger 0.18.0 (48 document
  templates), FormPromo 2.13.0 (76 film templates, each with its poster), FormShot 0.23.0 (2 material templates) and
  FormSubstrate 0.28.0 (5 graph templates). 360 templates and 59 demos from 22 apps, 419 items in all.
- Not added, because their repository has no templates folder of templates a person opens: FormPortal, FormCAD,
  FormDAM, FormMCP, Form.md, FormNET, FormAnything (its templates folder holds prompt texts), FormAvatar, FormBlocks,
  FormCraft, FormDepth, FormLingo, FormMark, FormMorpheus (starters, outside a templates folder), FormPath,
  FormPublisher, FormRig, FormSkills, FormSlot, FormSocial, FormSurface (its home screen pictures only), FormTools and
  FormTray. FormREC has one, but its repository is private. FormSculpt is still not gathered; formbench is left out.
- Each index item can say whether it opens on Android: `android` (true or false) and `android_note` (why not, or
  what does not work there), with the app's `android` block (`available`, `min_sdk`, `form_factors`) beside its
  items. They come from the family spec's per-app `android` field, so they appear once formadaptor's spec carries it;
  `format_version` stays 1 and a reader that does not know them ignores them. FormPromo's film export and
  FormSubstrate's agent steps carry a note. Run against a spec in formadaptor 0.5.0's shape built from the same
  checkouts, all 22 apps and 419 items were collected and checked: FormPDF's three demos open on Android, and every
  other app's items say the app has no Android build yet.
- `collect.py` reads a family spec with formadaptor's newer per-app fields (`android`, `mcp`, `skills`, `providers`,
  `assistant`, `agents` per platform, `menus`, `formslot`) and an older one without them alike, and stops, naming the
  app, on an `android` block without a true or false `available`. `scripts/family.spec.json` stays the spec of
  registry 0.25.1 until formadaptor proposes the newer one.
- `sources.json` patterns gain `meta_index` (one file describing many items, as FormCite's index), `list_key` (the
  list to count inside an object, as FormChem's files), `desktop_only` and `android_note`. `check.py` fails on
  Android fields that disagree with each other.
- The six apps were collected from the local checkouts of their `main` branches at the versions above, before their
  tags were fetched; formadaptor's next run collects them at their release tags. FormChem, FormCite, FormLedger and
  FormShot are not in the spec copy here yet, so a run with that copy would leave them out until formadaptor's newer
  spec lists them.

## 0.2.1 (2026-11-25)

- `collect.py` finds an app's checkout whatever the letter case of its folder. `sources.json` names FormAT, FormPDF and
  FormVFX as GitHub shows them (`formAT`, `formPDF`, `formVFX`); the family spec that formadaptor fetches the apps from
  writes the three in lower case, so on a case-sensitive disk the collection stopped at "format: no checkout at
  ../formai-templates-apps/formAT". The exact name is still tried first, and two folders that differ only in case are
  not guessed between.
- No collected file changes with this version; the tag `v0.2.0` stays what FormPublisher reads.

- FormWeb 0.28.0: its eight whole-site demos, the three before and five new starters (Coldmere Plumbing, Northfold
  Studio, The Slow Allotment, Wenlow Type Day, Fernhollow Pottery), each with its cover picture. 167 templates and 59
  demos from 16 apps, 226 items in all.
- Each index item gains `type` when its metadata names the kind of site (`business`, `portfolio`, `blog`, `event` or
  `shop`), and every item with a preview gains `preview_sha256`, for every app; `format_version` stays 1. FormPublisher
  0.10.0 reads both from the tag `v0.2.0` and shows no preview without a matching hash. `check.py` now fails on a
  preview whose hash is missing or differs, and on an unknown type.
- `collect.py` reads a meta path with placeholders (FormWeb's `{dir}/demo.json`) from the checkout root, takes the
  name, description and type from it, and prefers a licence and credit the meta file gives to the pattern's.
- FormWeb's demos carry their own licence and credit: only Lowlight names NASA and the ESA/Hubble picture, only
  Looking Back NASA, and every demo names the OFL fonts it embeds.
- Collected from FormWeb's branch `feat/whole-site-starters` at 5f630ae, version 0.28.0, before its tag exists. Before
  `v0.2.0` is tagged, the collection is run again at FormWeb's tag `v0.28.0` once FormWeb's pull request merges; it
  must give the same files, or the changes are committed with it.

## 0.1.0 (2026-11-21)

- The first gathering: 167 templates and 54 demos from 16 public Form apps, each at its newest release, under
  `apps/[catalogue id]/` with that app's licence and credits, and `index.json` listing every file with its size and
  SHA-256 for FormPortal's Stock & templates page. FormSculpt is not gathered for now.
- `sources.json` says, per app, which paths are templates and which are demos. `scripts/collect.py` copies them
  (a folder as one deterministic `.zip`), `scripts/build_index.py` writes the index, and `scripts/check.py` fails
  when the index and the files disagree, a file is over 50 MB, or a text file holds an emoji or a path from a
  person's machine. The `check` workflow runs it on every pull request and push to `main`.
