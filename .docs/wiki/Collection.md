# Collection

`scripts/collect.py` copies every app's templates and demos into `apps/`, as `sources.json` names them, and then runs `scripts/build_index.py`. It is the only way files get into `apps/`. formadaptor runs it after the family's releases; a maintainer can run it by hand with the same arguments ([[Getting-Started]]).

## Layout

| Path | What lives there |
| --- | --- |
| `scripts/collect.py` | The collector: `main`, `collect_app`, `release_version`, `android_of`, `checkout_of`, `match`, `write_zip`, `read_meta`, `index_meta` |
| `sources.json` | The input: which apps, which paths, which licences and credits |
| `scripts/family.spec.json` | The spec copy, rewritten by a `--family` run that changed files |
| `apps/[app id]/app.json` | The collector's output per app, the input of `scripts/build_index.py` |

## How it works

1. **Arguments.** `--apps-root DIR` is required. `--family FILE` limits the run to apps the spec lists with `public: true` and a `release`. `--only ID ...` limits it further; an id not in `sources.json` stops the run with exit 2. `--check` writes nothing.
2. **Staging.** The live `apps/` and `index.json` are copied into a temporary folder. Without `--only`, staged app folders that are no longer wanted are removed, so an app taken out of `sources.json` (or out of the spec) disappears.
3. **Per app.** `checkout_of` finds the folder named for `repo` inside DIR, trying the exact name first and then a single folder whose name matches without regard to case. `release_version` takes the version from the spec's `release.version`, else from a releases.json file in DIR (`{"repo": "vX.Y.Z"}`), else from `git describe --tags --exact-match`; with none of these the run stops. `android_of` reads the spec's `android` block, if any, and validates it.
4. **Copying.** `collect_app` clears the app's staged folder, copies the checkout's `LICENSE` (required), each `extra` file, and joins the credits files into one `CREDITS.md` with a heading per source file. Each pattern's globs are matched (symlinks skipped, `exclude` globs applied, files or folders according to `type`). A folder is written as a zip; a file is copied. The stored name comes from `store` (`{name}`, `{stem}`, `{parent}`, `{ext}`), and two items stored under one name stop the run.
5. **Metadata.** `meta` names a JSON file (relative to the item, the item itself with `"."`, or a checkout path with placeholders such as FormWeb's `{dir}/demo.json`). Otherwise `meta_index` gives one file that lists many items (FormCite). Name comes from `name` or `title`, else the file name in title case, or the parent folder with `name_from: parent`. Description from `description`, `summary` or `blurb`, else "Holds N things." with `describe_list`. Licence and credit from the metadata, else the pattern, else the app. `type` is kept only for business, portfolio, blog, event or shop. `desktop_only` and `android_note` come from the pattern and must be sentences. `preview` copies a picture the app ships into the app's previews folder.
6. **Index and compare.** `scripts/build_index.py --root [stage]` writes the staged index. The staged `apps/` and index (ignoring `generated`) are compared with the live ones. With `--check`, each differing path is printed and the exit is 1 if any. Otherwise the live `apps/` is replaced, `index.json` copied, and with `--family` the spec copied to `scripts/family.spec.json`.

Exit codes: 0 done (or nothing to change), 1 `--check` found differences, 2 a collection error, printed as `collect: [message]`.

## The contract

1. Every file under `apps/` comes from this script. Hand edits are closed in review (`CONTRIBUTING.md`) and would be overwritten by the next run anyway.
2. The output must stay deterministic. Anything new that writes bytes (a new archive type, a new metadata field) must give the same bytes for the same input; otherwise every formadaptor proposal turns into noise.
3. No network and no third-party module. The script runs in formadaptor's environment and in CI with `python3 -I`.
4. A pattern that matches nothing for an app stops the run (`no templates or demos matched`) rather than silently emptying that app. Keep that: an empty app in the index would make FormPortal show nothing for it.
5. `scripts/family.spec.json` is written only by this script. Editing it by hand would make its `content_sha256` and `source.registry_version` name a spec that never existed (`HASHOUT_LOG.md`).

## Gotchas

- `--only` does not remove other apps, but a run without it removes every app not collected. A `--family` run with a spec that lacks an app drops that app's folder.
- The version in `app.json` is whatever the version source said. The 0.3.0 run used local `main` checkouts with versions read from each app's src-tauri/tauri.conf.json and given through releases.json; formadaptor's later run used the spec's release versions, so some versions went down (FormLedger 0.18.0 to 0.17.0, for example). The spec is the authority.
- Hidden files (`.gitkeep`, `.DS_Store`) are left out of zips, and so are files in hidden folders.
- A file over 50 MB stops the run here, and is also a failure in `scripts/check.py`.

## Related

[[Data-Formats]] · [[Checks]] · [[Changing-It-Safely]]
