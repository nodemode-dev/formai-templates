# How Apps Use It

Three other repositories touch formai-templates: FormPortal and FormPublisher read it, and formadaptor writes to it through pull requests. None of them needs a GitHub account to read; every read is a plain request to `raw.githubusercontent.com`.

## Who reads what

| Repository | What it reads | Where |
| --- | --- | --- |
| FormPortal | `index.json` from main, then each file on request | core/src/templates.rs in formportal: `TEMPLATES_BASE` is the main branch's raw address |
| FormPublisher | FormWeb's items only (`apps/formweb/`), from the tag `v0.2.0` | backend/app/services/templates.py in formpublisher: `TEMPLATES_REF = "v0.2.0"`, overridden by the `FORMPUBLISHER_TEMPLATES_URL` environment variable |
| formadaptor | Writes `apps/`, `index.json` and `scripts/family.spec.json` | its targets.json entry `formai-templates`: runs `python3 -I scripts/collect.py --apps-root ../formai-templates-apps` with the family spec, on a branch whose name starts with bot/formadaptor- |

## FormPortal

FormPortal's Stock & templates page has a section per app, closed until opened. Nothing is fetched until the person asks; then FormPortal reads `index.json`, keeps only items whose kind is template or demo, whose path is a safe path under that app's own folder, and whose `sha256` is hex. A download streams to a `.part` file named by its hash, stops if it grows past the stated `bytes`, and is kept only when the SHA-256 matches. A mismatch keeps nothing and says so. On main, FormPortal's core/src/templates.rs does not read the `android` or `android_note` fields; they are for FormPortal and the apps to show once the spec carries Android blocks.

## FormPublisher

FormPublisher's File > Start from a Template... sheet offers FormWeb's site templates and demos. It reads a pinned tag, not main, so each FormPublisher release names the exact formai-templates release it was tested with. Its own checks: paths must be under `apps/formweb/`, the index is at most 4 MB, an item at most 128 MB, a preview at most 2 MB, and a preview is shown only when its `preview_sha256` matches. It keeps `type` only when it is one of the five site kinds.

## formadaptor

When the family spec changes (a release in the family), formadaptor checks out every app at its release into the apps folder, runs the collector with `--family`, and, if files changed, opens a pull request whose commit names every written file and every app whose release changed, as in `chore(family): FormPortal 0.80.0, FormAT 0.34.0, FormAvatar 0.16.0 and 41 more`. The `check` workflow runs on it and an owner merges it.

## What this means for a change here

- A change on main reaches every FormPortal at once. A broken `index.json` breaks the Stock & templates page for everyone until fixed.
- FormPublisher is unaffected until its own release moves `TEMPLATES_REF`. A change FormPublisher needs must be tagged here first.
- formadaptor's next run overwrites `apps/`, `index.json` and `scripts/family.spec.json` from the apps; a hand edit there does not survive.

## Related

[[Data-Formats]] · [[Changing-It-Safely]] · [[Architecture]]
