# Troubleshooting

Failures that have happened, or that the scripts report by design, with the fix for each. Sources: `CHANGELOG.md`, `HASHOUT_LOG.md` and the messages in `scripts/`.

## Collection

| Message or symptom | Cause | Fix |
| --- | --- | --- |
| `collect: format: no checkout at ../formai-templates-apps/formAT` | Before v0.2.1 the folder had to match `repo` exactly, and formadaptor wrote FormAT, FormPDF and FormVFX in lower case | Fixed in v0.2.1: a single folder whose name differs only in case is found. If two folders differ only in case, the script does not guess; remove one |
| `collect: X: no release version (give --family, .../releases.json, or a checkout at its tag)` | The checkout is on an untagged commit and no other version source was given | Check out the app's release tag, pass `--family`, or add `{"repo": "vX.Y.Z"}` to a releases.json file in the apps folder (as the 0.3.0 run did for local `main` checkouts) |
| `collect: X: the checkout has no LICENSE` | The app's repository has no `LICENSE` at its root at that commit | Fix it in the app; nothing is gathered without a licence |
| `collect: X: credits file not found: ...` | A path in the app's `credits` list moved | Update `credits` in `sources.json` to the new path |
| `collect: X: no templates or demos matched` | The app moved or renamed its templates folder, or the checkout is wrong | Check the checkout, then update the pattern's `glob` |
| `collect: X: two items would be stored as ...` | Two matches give the same stored name | Give the pattern a `store` with `{parent}` or another placeholder |
| `collect: X: meta_index ... is not in the checkout` | The app's index file moved | Update `meta_index.file` |
| `collect: X: the spec's android block has no true or false available` (or bad `min_sdk`, unknown form factor) | formadaptor's spec carries a malformed Android block | Fix the spec at its source (formadaptor, from formcompiler's registry); never by editing `scripts/family.spec.json` |
| `collect: X: desktop_only must be a sentence saying why` | An empty or non-text `desktop_only` or `android_note` in `sources.json` | Write a full sentence, in the app's own words |
| A run drops an app's whole folder | A run without `--only`, with a spec that does not list the app as public with a release | Expected: the app is no longer published. Check the spec if it should be |
| `--check` lists FormChem, FormCite, FormLedger and FormShot as removed | Seen in the 0.3.0 work, with the older registry 0.25.1 spec copy that did not list them | A newer spec lists them; the copy on main (registry 0.34.1) does |

## Index and check

| Message or symptom | Cause | Fix |
| --- | --- | --- |
| `X: SHA-256 differs from the index` or a size mismatch | A file under `apps/` was changed by hand, or the index was not rebuilt | Run the collector (or `python3 -I scripts/build_index.py`) instead of editing; never hand-edit `apps/` |
| `apps/...: not in index.json` | A file was added under `apps/` outside the collector | Remove it, or add it through `sources.json` |
| `emoji or pictograph U+...` in a markdown file | The scan covers every text file, this wiki included | Remove the character |
| `a path from a person's machine` | A real home folder path inside a template or a page | Fix it in the app (for a template) or here (for a page); placeholder names such as user, runner or example are allowed in place of a real user name |
| `X: over 50 MB` | An item is too big to publish here | Leave it out of the pattern with `exclude`, or have the app ship a smaller one |
| `index.json: X: does not open on Android but has no android_note` | An app with `available: true` has an item marked `desktop_only` with no sentence | Give `desktop_only` a sentence; `build_index.py` copies it into the note |

## The README table does not match FormPortal

The README's table was written from the 0.3.0 run, whose versions came from local checkouts. formadaptor's later run used the spec's release versions, so on main some versions in `index.json` differ from the README (FormLedger 0.17.0 in the index, 0.18.0 in the README, and newer versions for most apps). `index.json` is what FormPortal shows. Print the current table with `python3 -I scripts/build_index.py --table` and update the README in a pull request.

## Related

[[Collection]] · [[Checks]] · [[Changing-It-Safely]]
