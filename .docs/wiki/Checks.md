# Checks

`scripts/check.py` is the repository's one gate. It reads `index.json` and the files and fails when they disagree, or when anything in the repository is unfit to publish. The `check` workflow runs it on every pull request and on every push to main, so formadaptor's proposals and hand-made changes pass the same test.

## Layout

| Path | What lives there |
| --- | --- |
| `scripts/check.py` | The check: `main`, `safe_path`, `scan_file`, `scan_text`, `text_of` |
| `.github/workflows/check.yml` | The `check` job: checkout without credentials, Python 3.12, `python3 -I scripts/check.py`, and the output written to the run's summary |

## How it works

Run `python3 -I scripts/check.py` (or with `--root DIR` for another tree). Each problem is printed as one line, then `check: N problem(s)` and exit 1. A clean tree prints `check: 419 items in 22 apps match their files` on main today, and exits 0.

| Rule | The line it prints |
| --- | --- |
| The index names the right format | `index.json: format must be formai-templates, format_version 1` |
| Each app has `id`, `name`, `licence`, `version`, `items`, and a `LICENSE` in its folder under `apps/` | `app X has no ...`, `apps/X: no LICENSE` |
| An app's `android` block has a true or false `available`, a list of known form factors and an integer `min_sdk` | `android needs available true or false, ...` |
| Item ids are unique, `kind` is template or demo, there is a licence, `type` is a known site kind | `is used twice`, `kind must be template or demo`, `no licence`, `type must be ...` |
| An item has `android` exactly when its app has a block, and a `false` comes with an `android_note` | `android must be true or false exactly when ...`, `does not open on Android but has no android_note` |
| `path` and `preview` are plain paths under `apps/[app id]/`; the file exists with the stated size and SHA-256; a preview has a matching `preview_sha256` | `is not a plain path`, `missing`, `N bytes, the index says M`, `SHA-256 differs`, `no preview_sha256 ...` |
| Apps are sorted by id | `apps are not sorted by id` |
| Every file under `apps/` is in the index, apart from each app's `app.json`, `LICENSE`, `LICENSE-*` and `CREDITS.md` | `not in index.json` |
| No file over 50 MB | `over 50 MB` |
| No emoji or pictograph in any text file of the repository, including text inside a `.zip` or `.formpkg` | `emoji or pictograph U+XXXX` |
| No path from a person's machine (a Users or home folder followed by a user name, on macOS, Linux or Windows), except the placeholder names user, runner, username, name, you, me and example | `a path from a person's machine` |
| Every `.zip` opens | `not a readable zip` |

The text scan covers the whole repository except `.git`, so it also reads the README, this wiki and the scripts. Files with a known media extension, files with a NUL byte in their first 8 KB, files that are not UTF-8, and text files over 8 MB are skipped.

## The contract

1. The check stays standard library only and offline; the workflow runs it with `contents: read`, no secrets and `persist-credentials: false`.
2. A new field in the index gets a rule here in the same pull request, or the check would pass on bad data.
3. Anything that loosens a rule (a new allowed home name, a bigger size limit) is a decision for `HASHOUT_LOG.md`, with the reason.

## Gotchas

- The scan reads this wiki too: an emoji or a real home folder path written on a wiki page fails CI.
- The check does not know the source apps. A file that matches the index but is the wrong template passes; that is what the collection's determinism and review are for.
- `--root` points the check at a scratch copy, which is how changes to the scripts were tried in the 0.3.0 work without touching the real tree.

## Related

[[Data-Formats]] · [[Collection]] · [[Development-Workflow]]
