# Changing It Safely

What to do for each kind of change, and what to run before the pull request. The rule behind all of them: `apps/` and `index.json` are outputs. Change the inputs (`sources.json`, the scripts, or the app itself) and let the collector write the outputs.

## Changing a template or demo

Do it in the app's own repository, as that app's CONTRIBUTING says. After the app's next release, formadaptor proposes the copy here. A pull request that edits files under `apps/` by hand is closed (`CONTRIBUTING.md`).

## Adding an app

1. The app must be public and have a release, and its repository must have a templates folder of templates a person opens. Prompt texts, scaffolds with placeholders and home-screen pictures do not count (`HASHOUT_LOG.md`, "the six apps added in 0.3.0").
2. Add one entry to `sources.json`: `id` (the catalogue id from the family spec), `repo` (as GitHub writes it), `name`, `licence`, `credits` (every credits file that covers the items) and `patterns`. Add `extra` for any separate licence file the items need.
3. Licences: nothing whose licence is unknown or forbids redistribution or changes (NC, ND). Add the app's row to `LICENSES.md`.
4. Run the collection for that app against a checkout at its release, then the check:

```sh
python3 -I scripts/collect.py --apps-root DIR --only [app id]
python3 -I scripts/check.py
python3 -I scripts/build_index.py --table
```

5. Update the README table from the `--table` output, add a CHANGELOG entry, and open the pull request.

## Changing a pattern

Patterns decide which files are items and what they are called. A changed glob or `store` renames or removes items (an item's id is built from its stored file name), so say in the CHANGELOG what moved. Run `--only [app id]` and read the list of changed files before committing. Use `desktop_only` for an item that needs a desktop-only feature and `android_note` for one that opens on Android with something missing; both must be full sentences, in the app's own words.

## Changing the scripts

1. Keep the standard library only, no network, and deterministic output ([[Collection]]).
2. Try the change on a scratch copy: copy the repository, run the collector there with `--check` against the same checkouts (it must report nothing when no input changed), and run `python3 -I scripts/check.py --root [copy]`.
3. A change to what the collector writes must leave a rerun with unchanged inputs printing `collect: nothing changed`.
4. Add the matching rule to `scripts/check.py` and the field to the `notes` in `sources.json` and to [[Data-Formats]].
5. Log the reason in `HASHOUT_LOG.md` with the version and a date in US Eastern time.

## Changing the index format

`index.json` is read by FormPortal and FormPublisher. An optional new field is allowed at `format_version` 1 (both readers ignore unknown fields). Renaming, removing or changing the meaning of a field needs FormPortal changed first, a new `format_version` here, and a new tag that FormPublisher can move to.

## Never

- Edit `scripts/family.spec.json` by hand.
- Commit a template that is not in its app's release.
- Replace a published tag (FormPublisher pins `v0.2.0`).

## Related

[[Development-Workflow]] · [[How-Apps-Use-It]] · [[Checks]]
