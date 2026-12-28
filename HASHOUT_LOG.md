# HASHOUT_LOG · formai-templates

Why things are the way they are. Current version: 0.3.1. Last updated: 2026-12-25 (US Eastern).

### scripts/collect.py · a zip whose contents did not change is kept

- refers-to: scripts/collect.py :: same_zip, write_zip, collect_app
- logged: v0.3.1 · 2026-12-25

Deflate output depends on the compression library, so another machine rewrote zips whose files were the same. The zip in `apps/` is now kept when its names and contents match. No published hash changes.

### sources.json · media-only demos

- refers-to: sources.json :: description; scripts/collect.py :: collect_app
- logged: v0.3.1 · 2026-12-25

Some demos hold footage, pictures or sound and no project file. They are kept and say so; a pattern's `description` is used only when the app's metadata gives none. The text reached `index.json` with the collection of 2026-12-25. Whether to drop these demos is the owner's decision.

### apps/, index.json · gathered without a spec on 2026-12-25

- refers-to: scripts/collect.py :: release_version, main; scripts/family.spec.json
- logged: v0.3.1 · 2026-12-25

The collector was run over a clone of each app at its newest published release, versions given in a `releases.json`. No family spec was used: the one published then named older releases and would have put Android answers in the index that no release bears out. So no item carries an Android field and the spec copy is unchanged.

### .github/workflows/tags.yml · the version tags

- refers-to: scripts/tag_versions.py :: missing, main; .github/workflows/tags.yml
- logged: v0.3.1 · 2026-12-25, changed 2026-12-28

No version had a tag although FormPublisher reads `v0.2.0`. After each push to main the job tags every commit of main itself that changed `VERSION` to a number without a tag; for a pull request that is its merge. It tagged the commit inside the pull request at first, and its first run failed on all four versions: GitHub refuses a tag that a workflow puts on any commit but the newest. Those four were pushed by hand, on the commits that run named. An older version without a tag is still printed as a command for a person, and the run fails so that somebody sees it. It never forces a push, so a tag that exists stays. `v0.1.0` is not made: `VERSION` was added there, not changed, and that commit holds no files. Only this job has `contents: write`.

### scripts/family.spec.json · kept as formadaptor wrote it

- refers-to: scripts/collect.py :: android_of, main
- logged: v0.3.0 · 2026-12-14

The copy is formadaptor's generator contract: byte for byte the spec the collection was last run with, rewritten only by `collect.py --family` when the output changes. It is not edited by hand, because its `content_sha256` and `source.registry_version` would then name a spec that never existed. When 0.3.0 was made, formadaptor 0.5.0, which adds the per-app Android, MCP, skills, providers, assistant, menus and formslot fields, was not yet merged or run against GitHub, so the collector learned to read them and the copy stays at registry 0.25.1. formadaptor's next proposal brings the new spec, and with it each item's `android`.

formadaptor 0.5.0 puts the agent dock's lists inside `agents` (`desktop`, `android`) beside the `mcp` and `skills` that formMCP and formskills read. `collect.py` reads none of `agents`, so either shape works here.

### index.json · android only from the spec

- refers-to: scripts/build_index.py :: build; scripts/check.py :: main
- logged: v0.3.0 · 2026-12-14

An item's `android` is present only when its app's spec entry had an `android` block. Guessing `true` or `false` without it would put a claim in the index that no app made. `desktop_only` and `android_note` live on the pattern in `sources.json` because they describe what an item needs, which this repository can read in the app's own files; whether the app has an Android build at all is formadaptor's to say.

### sources.json · the six apps added in 0.3.0

- refers-to: sources.json
- logged: v0.3.0 · 2026-12-14

Only an app's own templates folder counts: FormChem, FormCite, FormLedger, FormPromo, FormShot and FormSubstrate. Not added: FormAnything (its `backend/app/templates` holds the engine's prompt texts), FormSubstrate's `common`, `python` and `rust` (scaffolds for a new app, with placeholders, not something a person opens), FormMorpheus (its starters sit in `frontend/public/starters`, not a templates folder), FormREC (private), and every app with no templates folder. FormPromo's `android_note` comes from its README: film export uses Chromium from Playwright. FormSubstrate's comes from `backend/app/services/runs/agent.py`: agent steps run the `claude` command, which an Android device has only through Termux.

The six were collected from the local checkouts of each app's `main` (no tags in those clones), with the version read from the checkout's `src-tauri/tauri.conf.json` and given in a `releases.json` beside them. The next run of formadaptor collects them again at their release tags.
