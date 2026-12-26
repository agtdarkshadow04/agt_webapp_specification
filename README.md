# AGT Web Application Specification

> **AI Disclosure:** This specification was created using generative AI.

The normative standard for every Alliance of Galactic Travellers (AGT) web application: stack, repository
layout, API, data storage, configuration, authentication, security, logging, backups, UI design,
internationalization, deployment, testing, documentation and versioning. Its readers are mainly the AI coding
agents that build and maintain AGT apps.

**The spec:** [`agt-webapp-spec.md`](agt-webapp-spec.md). **What changed:** [`CHANGELOG.md`](CHANGELOG.md).

**Reference implementation:** [AGT Event Calendar](https://github.com/agtdarkshadow04/agt_event_calendar).

## Using the spec in an app

Each app keeps a pinned copy of the spec version it follows (SPEC-2):

1. Pick a release tag (`vX.Y.Z`; the newest is the default for new apps). `v6.0.0` is the first production-ready
   version; earlier tags are development releases.
2. Copy `agt-webapp-spec.md` and `rules.json` from that tag to `docs/agt-webapp-spec.md` and
   `docs/agt-webapp-rules.json` in the app, unmodified (SPEC-2, SPEC-5):

   ```bash
   curl -fsSL https://raw.githubusercontent.com/agtdarkshadow04/agt_webapp_specification/vX.Y.Z/agt-webapp-spec.md \
     -o docs/agt-webapp-spec.md
   curl -fsSL https://raw.githubusercontent.com/agtdarkshadow04/agt_webapp_specification/vX.Y.Z/rules.json \
     -o docs/agt-webapp-rules.json
   ```

   `rules.json` is an index of every rule: its section, level, the optional features it applies to (§0.2), a
   one-line summary, and the lines it spans in the spec, so an agent can read only the rules that apply to the app.
   It also gives each section's introduction lines: an agent that reads only some lines also reads §0 and the
   introduction of every section whose rules it reads and of the section that contains it (§18 for §18.1), because
   those can bind too.

   The rule index, the profile (step 5) and the deviations file (step 6) exist from `v9.0.0`: for an earlier tag,
   skip the second download and step 5, and list deviations in the table of `AGENTS.md` that the pinned DOC-2
   describes instead of step 6.

3. In the app's `AGENTS.md`, link to the copy and name the version and tag, for example "follows the AGT Web
   Application Specification v4.0.0 (`agt_webapp_specification@v4.0.0`)". From `v9.0.0`, it has DOC-2's fixed shape
   and 12 KB budget: a `## Spec` part that links the rule index, the profile and the deviations file, and a short
   **Where things live** that links the full file map in `docs/FILES.md`.
4. Copy the logo and fonts from `assets/` at the same tag into `public/`, unmodified, with the licence files
   (UI-15), `assets/css/agt-base.css` to `src/agt-base.css`, imported first by `src/styles.css` (UI-16), and
   `assets/js/theme.js` to `public/theme.js`, loaded first in `index.html`, `admin.html` and `embed.html` (UI-2).
   [`assets/README.md`](assets/README.md) lists each file's SHA-256, source and licence.
5. Write `docs/agt-app-profile.json` (SPEC-6): the app's slug, the spec version, and the tags of §0.2 for the
   optional features it has, with its database engine. SPEC-6 shows the format and a `jq` command that lists the
   rules that apply.
6. From `v9.0.0`, list every rule the app doesn't meet in `docs/agt-deviations.json` (DOC-3), never by editing the
   copy, and check the file in a test.

To move an app to a newer spec version, follow SPEC-3: one PR that replaces the copy and the rule index, updates
`AGENTS.md`, updates the profile's `specVersion` and checks its `features` against the new §0.2 table, and implements
the new rules or lists them as `to-fix` entries in `docs/agt-deviations.json`. Open that PR within 90 days of each major
release, and merge it within those 90 days when the release leaves the app more than one major behind (SPEC-7).
`CHANGELOG.md` lists what changed in each version, with upgrade notes for major versions.

## Changing the spec

Follow SPEC-4: open a PR here that changes only the spec and the files that go with it (`rules.json`, this README,
`CHANGELOG.md`, `AGENTS.md`, `assets/`, `scripts/` and `.github/`), bumps the version in the spec's header, and adds
a `CHANGELOG.md` entry. Requirement IDs are stable: never reuse or renumber one, and
a removed rule keeps its ID, marked *Removed*.
Before opening the PR, run:

```bash
python3 scripts/check_spec.py
```

It checks that internal links resolve; that requirement IDs are unique, that every ID the spec, `CHANGELOG.md` and
this README cite is defined, and that no ID of the previous release tag is gone; that every rule states its strength
with MUST, SHOULD or MAY and has no lowercase "must" or "should"; that every error code named with its status
(`` `409 conflict` ``) is in the API-6 status table, and every `config.yaml` key of a known group
(`` `session.ttlHours` ``) is in CFG-5 or CFG-6; that the header version matches the newest `CHANGELOG.md` entry;
that the assets match their SHA-256; and that `rules.json` is what the spec generates (SPEC-5). After changing
the spec, regenerate the index with `python3 scripts/check_spec.py --write` and commit it with the change. CI runs
the check on every pull request and push to `main` (`.github/workflows/check.yml`).

Releases are annotated tags `vX.Y.Z` on `main`, created when the maintainer asks, plus a GitHub Release with the
version's `CHANGELOG.md` section. Tags are never moved. While a version is unreleased, the maintainer may also tag release
candidates `vX.Y.Z-rc.N`, so the reference implementation can build against it (SPEC-1); they are never used on a
live instance.
