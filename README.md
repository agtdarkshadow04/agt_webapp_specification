# AGT Web Application Specification

> **AI Disclosure:** This specification was created using generative AI.

The normative standard for every Alliance of Galactic Travellers (AGT) web application: stack, repository
layout, API, data storage, configuration, authentication, security, logging, backups, UI design,
internationalization, deployment, testing, documentation and versioning. Its readers are mainly the AI coding
agents that build and maintain AGT apps.

**The spec** is two documents that share one numbering:

| Document | For |
| --- | --- |
| [`agt-webapp-spec.md`](agt-webapp-spec.md), the **app spec** | Anyone who builds or changes an app |
| [`agt-webapp-core-spec.md`](agt-webapp-core-spec.md), the **core spec** | Anyone who changes the shared core or its libraries |

**What changed:** [`CHANGELOG.md`](CHANGELOG.md).

**The shared code:** [`agt_webapp_core`](https://github.com/agtdarkshadow04/agt_webapp_core) implements the core spec.
New apps start from [`agt_webapp_template`](https://github.com/agtdarkshadow04/agt_webapp_template).

## Using the spec in an app

Each app keeps a pinned copy of the app spec of the version it follows (SPEC-2). The steps below are for `v9.0.0` and
later; for an earlier tag, follow the README at that tag.

1. Pick a release tag (`vX.Y.Z`; the newest is the default for new apps). `v6.0.0` is the first production-ready
   version; earlier tags are development releases.
2. Copy `agt-webapp-spec.md` and `rules.json` from that tag to `docs/agt-webapp-spec.md` and
   `docs/agt-webapp-rules.json` in the app, unmodified (SPEC-2, SPEC-5). The core spec is not copied: an app meets it
   by using the core, and an agent opens it at the same tag when it needs a rule.

   ```bash
   curl -fsSL https://raw.githubusercontent.com/agtdarkshadow04/agt_webapp_specification/vX.Y.Z/agt-webapp-spec.md \
     -o docs/agt-webapp-spec.md
   curl -fsSL https://raw.githubusercontent.com/agtdarkshadow04/agt_webapp_specification/vX.Y.Z/rules.json \
     -o docs/agt-webapp-rules.json
   ```

   `rules.json` is an index of every rule in both documents: its document, section and level, whether it binds the
   app, the core or both, the optional features it applies to (§0.2), a one-line summary, and the lines it spans, so
   an agent can read only the rules that apply to the app. It also gives each section's introduction lines: an agent
   that reads only some lines also reads §0 and the introduction of every section whose rules it reads and of the
   section that contains it (§18 for §18.1), because those can bind too.
3. Install the core and the libraries the app needs from one release of `agt_webapp_core`, unedited (PKG-1, PKG-2).
   They bring the logo, fonts, base stylesheet and theme loader (UI-15).
4. In the app's `AGENTS.md`, link to the copy and name the version, the tag and the core version, in the parts DOC-2
   lists.
5. Write `docs/agt-app-profile.json` (SPEC-6): the app's slug, the spec version, and the tags of §0.2 for the optional
   features it has. SPEC-6 shows the format and a `jq` command that lists the rules that apply.
6. List every rule the app doesn't meet in `docs/agt-deviations.json` (DOC-3), never by editing the copy, and check
   the file in a test.

To move an app to a newer spec version, follow SPEC-3: one PR that replaces the copy and the rule index, updates
`AGENTS.md`, updates the profile's `specVersion` and checks its `features` against the new §0.2 table, and implements
the new rules or lists them as `to-fix` entries in `docs/agt-deviations.json`. There is no deadline, but a security
fix never waits for a spec upgrade, and the core fixes only its current and its previous major version (SPEC-7,
CORE-4). `CHANGELOG.md` lists what changed in each version, with upgrade notes for major versions.

## Changing the spec

Follow SPEC-4: open a PR here that changes only the two spec documents and the files that go with them (`rules.json`,
this README, `CHANGELOG.md`, `AGENTS.md`, `assets/`, `scripts/` and `.github/`), bumps the version in both headers,
and adds a `CHANGELOG.md` entry. A new or stricter MUST names the case it prevents. Requirement IDs are stable: never
reuse or renumber one, and a removed rule keeps its ID, marked *Removed*. Before opening the PR, run:

```bash
python3 scripts/check_spec.py
```

It checks that internal links resolve; that every section number and requirement ID is in exactly one document, that
every `APP` rule names the core rules it belongs to, that every ID the spec, `CHANGELOG.md` and this README cite is
defined, and that no ID of the previous release tag is gone; that every rule states its strength with MUST, SHOULD or
MAY and has no lowercase "must" or "should"; that every error code named with its status (`` `409 conflict` ``) is in
the API-6 status table, and every `config.yaml` key of a known group (`` `session.ttlHours` ``) is in CFG-5 or CFG-6;
that both header versions match the newest `CHANGELOG.md` entry; that the assets match their SHA-256; and that
`rules.json` is what the documents generate (SPEC-5). After changing the spec, regenerate the index with `python3
scripts/check_spec.py --write` and commit it with the change. CI runs the check on every pull request and push to
`main` (`.github/workflows/check.yml`).

Releases are annotated tags `vX.Y.Z` on `main`, created when the maintainer asks, plus a GitHub Release with the
version's `CHANGELOG.md` section, once the core has a release candidate that implements the version (SPEC-9). Tags are
never moved. While a version is unreleased, the maintainer may also tag release candidates `vX.Y.Z-rc.N`, so the core,
the template and apps can build against it (SPEC-1); they are never used on a live instance.
