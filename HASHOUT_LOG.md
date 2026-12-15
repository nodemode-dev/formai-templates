# HASHOUT_LOG · formai-templates

Why things are the way they are. Current version: 0.3.0. Last updated: 2026-12-14 (US Eastern).

### scripts/family.spec.json · kept as formadaptor wrote it

- refers-to: scripts/collect.py :: android_of, main
- logged: v0.3.0 · 2026-12-14

The copy is formadaptor's generator contract: byte for byte the spec the collection was last run with, rewritten only by `collect.py --family` when the output changes. It is not edited by hand, because its `content_sha256` and `source.registry_version` would then name a spec that never existed. When 0.3.0 was made, formadaptor had not yet written a spec with the per-app Android, MCP, skills, providers, assistant, agents, menus and formslot fields, so the collector learned to read them and the copy stays at registry 0.25.1. formadaptor's next proposal brings the new spec, and with it each item's `android`.

The newer spec reuses the name `agents` for `{"desktop": [...], "android": [...]}` where the older one has `{"mcp": bool, "skills": path}`. `collect.py` reads neither, so both work here; formMCP and formskills read `agents.mcp` and `agents.skills` today.

### index.json · android only from the spec

- refers-to: scripts/build_index.py :: build; scripts/check.py :: main
- logged: v0.3.0 · 2026-12-14

An item's `android` is present only when its app's spec entry had an `android` block. Guessing `true` or `false` without it would put a claim in the index that no app made. `desktop_only` and `android_note` live on the pattern in `sources.json` because they describe what an item needs, which this repository can read in the app's own files; whether the app has an Android build at all is formadaptor's to say.

### sources.json · the six apps added in 0.3.0

- refers-to: sources.json
- logged: v0.3.0 · 2026-12-14

Only an app's own templates folder counts: FormChem, FormCite, FormLedger, FormPromo, FormShot and FormSubstrate. Not added: FormAnything (its `backend/app/templates` holds the engine's prompt texts), FormSubstrate's `common`, `python` and `rust` (scaffolds for a new app, with placeholders, not something a person opens), FormMorpheus (its starters sit in `frontend/public/starters`, not a templates folder), FormREC (private), and every app with no templates folder. FormPromo's `android_note` comes from its README: film export uses Chromium from Playwright. FormSubstrate's comes from `backend/app/services/runs/agent.py`: agent steps run the `claude` command, which an Android device has only through Termux.

The six were collected from the local checkouts of each app's `main` (no tags in those clones), with the version read from the checkout's `src-tauri/tauri.conf.json` and given in a `releases.json` beside them. The next run of formadaptor collects them again at their release tags.
