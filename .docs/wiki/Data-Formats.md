# Data Formats

Four JSON files carry everything: `sources.json` (what to collect), each `apps/[app id]/app.json` (what was collected), `index.json` (what the apps read) and `scripts/family.spec.json` (the spec the last collection used). Only `index.json` is a public contract; the others are internal to this repository and formadaptor.

## Layout

| Path | Written by | Read by |
| --- | --- | --- |
| `sources.json` | People, in a reviewed pull request | `scripts/collect.py` |
| `apps/[app id]/app.json` | `scripts/collect.py` | `scripts/build_index.py`, `scripts/check.py` (as a known meta file) |
| `index.json` | `scripts/build_index.py` | `scripts/check.py`, FormPortal, FormPublisher |
| `scripts/family.spec.json` | `scripts/collect.py --family` | formadaptor (its spec copy) |

## index.json

```json
{
  "format": "formai-templates",
  "format_version": 1,
  "generated": "2026-12-16T06:09:53Z",
  "apps": [
    { "id": "formweb", "name": "FormWeb", "licence": "Apache-2.0", "version": "0.43.0",
      "items": [
        { "id": "formweb/demos/coldmere-plumbing", "kind": "demo", "name": "Coldmere Plumbing",
          "description": "A plumbing and heating firm with services and prices, ...",
          "path": "apps/formweb/demos/coldmere-plumbing.fweb",
          "bytes": 949338, "sha256": "64 hex characters", "licence": "Apache-2.0; OFL-1.1 (fonts)",
          "credit": "Pictures drawn for the site, no photographs, listed in CREDITS.md", "type": "business",
          "preview": "apps/formweb/previews/coldmere-plumbing.webp", "preview_sha256": "64 hex characters" }
      ] }
  ]
}
```

| Field | Meaning |
| --- | --- |
| `format`, `format_version` | Always `formai-templates` and `1`. A new meaning for a field needs a new `format_version` and a change in FormPortal first |
| `generated` | A machine timestamp of when the index was written (ISO 8601 with a `Z` suffix; the one on main, `2026-12-16T06:09:53Z`, is 1:09 AM US Eastern on December 16, 2026). It is the only field that changes between two runs on the same files |
| app `id`, `name`, `licence`, `version` | The catalogue id (`formslide` for FormDeck, `formext` for form.ext, `format` for FormAT), the display name, the app's licence and the collected release |
| item `id` | `[app id]/[templates or demos]/[stored file stem]`, unique |
| `kind` | `template` or `demo` |
| `path` | One file under `apps/[app id]/` |
| `bytes`, `sha256` | Size and SHA-256 of that file; readers keep a download only when both match |
| `licence`, `credit` | The item's own, from its metadata, else its pattern, else the app |
| `type` | Only when the metadata names a site kind: business, portfolio, blog, event or shop |
| `preview`, `preview_sha256` | Only when the app ships a picture for the item (since v0.2.0) |
| app `android` | The spec's Android block: `available`, `min_sdk`, `form_factors` (desktop, tablet, phone) |
| item `android`, `android_note` | Whether the item opens in the Android app, and why not or what does not work there |

Apps are sorted by id; items with templates first, then by name. The Android fields exist only when the app's spec entry has an `android` block. The spec copy on main (registry 0.34.1) has none for any app, so today's index carries no Android field at all; the code path was tested in the 0.3.0 work against a locally built spec ([[Home]]). When a block arrives, an app with `available: false` gives every item `android: false` and the note "The app has no Android build."; otherwise an item with `desktop_only` gets `false` and that sentence as its note, and an item with `android_note` opens and carries the note.

## sources.json

The top-level `notes` field documents every field and is the reference. In short, each entry of `apps` has:

| Field | Meaning |
| --- | --- |
| `id`, `name`, `repo`, `licence` | Catalogue id, display name, repository folder name (case as GitHub shows it, for example `formAT`), licence |
| `credits` | Credits files in the checkout, joined into `CREDITS.md`; a listed file that is missing stops the run |
| `extra` | `{"from", "to"}` pairs, extra licence files copied as `LICENSE-*` (form.ext, FormWeb's OFL fonts) |
| `patterns` | One or more of: `glob` (one or a list), `type` (`file` or `folder`), `kind`, `exclude`, `store`, `meta`, `meta_index`, `name_from`, `licence`, `credit`, `preview`, `describe_list`, `list_key`, `desktop_only`, `android_note` |

## apps/[app id]/app.json

`id`, `name`, `repo`, `licence`, `version`, optional `android`, and `items`: each with `file` (relative to the app folder), `kind`, `name`, `description`, `licence`, `credit`, `source` (the path in the app's repository), and optional `type`, `preview`, `desktop_only`, `android_note`. It is the record of what was read, so the index can be rebuilt without the checkouts.

## scripts/family.spec.json

formadaptor's family spec, generated from formcompiler's registry: `format`, `format_version`, `generated`, `source` (`repository`, `registry_version`), `content_sha256`, and `apps` (45 entries on main). The collector uses only `id`, `public`, `release.version` and `android` per app. The per-app fields formadaptor added in 0.5.0 (`mcp`, `skills`, `providers`, `assistant`, `menus`, `formslot`, and `agents.desktop` and `agents.android` beside `agents.mcp` and `agents.skills`) are read past and left alone.

## The contract

1. `index.json` changes shape only with FormPortal. Adding an optional field is allowed at `format_version` 1 (readers ignore unknown fields, as `preview` and `android` did); changing or removing one is not.
2. Every path in the index is a plain relative path under `apps/[app id]/`. FormPortal drops items whose path is not under the app's own folder or whose `sha256` is not hex.
3. An Android answer comes from the spec, never guessed here (`HASHOUT_LOG.md`, "android only from the spec").

## Related

[[Collection]] · [[Checks]] · [[How-Apps-Use-It]]
