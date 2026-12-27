# AGT Web Application Specification

| | |
| --- | --- |
| **Spec version** | 9.0.0 |
| **Status** | Normative. 6.0.0 is the first production-ready version; earlier versions were development releases, and apps that follow one should move to 6.0.0 (SPEC-3) |
| **Audience** | AI coding agents and people who design, build, review or maintain AGT web applications |
| **Two documents** | This one, the **app spec**, is for anyone who builds or changes an app. The **core spec**, [`agt-webapp-core-spec.md`](https://github.com/agtdarkshadow04/agt_webapp_specification/blob/v9.0.0/agt-webapp-core-spec.md), is for anyone who changes the shared code. One numbering covers both: a rule ID or a section number is in exactly one of them |
| **Source** | [`agtdarkshadow04/agt_webapp_specification`](https://github.com/agtdarkshadow04/agt_webapp_specification), released as tags `vX.Y.Z` (SPEC-1) |
| **Shared code** | [`agtdarkshadow04/agt_webapp_core`](https://github.com/agtdarkshadow04/agt_webapp_core): the core and its libraries (§1.1) |
| **Starter app** | [`agtdarkshadow04/agt_webapp_template`](https://github.com/agtdarkshadow04/agt_webapp_template): start a new app from its latest release (PKG-5) |
| **Assets** | [`assets/`](https://github.com/agtdarkshadow04/agt_webapp_specification/blob/v9.0.0/assets/README.md) in the source repository: the AGT logo, fonts, base stylesheet and theme loader, with SHA-256, sources and licences (UI-15) |
| **Owner** | Alliance of Galactic Travellers; maintained by [`agtdarkshadow04`](https://github.com/agtdarkshadow04) |
| **Release date and approval** | The date of this version's section in `CHANGELOG.md`. A version is approved when the owner merges its release PR and creates the annotated tag `vX.Y.Z` (SPEC-1); the tag's GitHub Release is the record |
| **Security contact** | Report vulnerabilities in the spec or in an AGT app privately through the repository's **Security** tab → **Report a vulnerability** (GitHub private vulnerability reporting), never in a public issue |

This document defines how every Alliance of Galactic Travellers (AGT) web application is built on the shared AGT core:
naming, using the core and its libraries, the app's own pages, data and tests, deployment, documentation and releases.
Follow it whenever you create a new AGT app or change an existing one.

## 0. How to use this document

- **Keywords.** MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are used as in RFC 2119. A MUST is never optional. Where a
  SHOULD is not followed, record the reason in the app's deviations file (DOC-3).
- **Requirement IDs.** Rules carry IDs such as `API-3`. Cite them in commit messages, PR descriptions and
  reviews ("Implements CFG-4"), and when you record a deviation.
- **Placeholders.** Every app has a slug in three forms, plus a display name (see [§2](#2-naming)):

  | Placeholder | Form | Example (calendar) |
  | --- | --- | --- |
  | `<app>` | kebab-case | `event-calendar` |
  | `<app_snake>` | snake_case | `event_calendar` |
  | `<APP>` | UPPER_SNAKE_CASE | `EVENT_CALENDAR` |
  | `<App Name>` | Display name | `AGT Event Calendar` |

- **Precedence.** This spec is the baseline. An app's `AGENTS.md` MAY tighten a rule but MUST NOT loosen one unless
  the app's `docs/agt-deviations.json` lists the rule, giving the rule ID and the reason (DOC-3). A deviation that is
  not documented is a bug.
- **When the spec is silent,** the core decides, **at the core version the app uses** (PKG-1), so a new core release
  never changes what an app has to do. This covers only what users, operators or other apps can see. How the template
  or another app organizes its own code is an example, not a rule.
- **Rules in the core spec.** An app meets a core rule by using the unedited core (PKG-2). Where a core rule also
  needs something from the app's own code, a rule of [§4.2](#42-the-apps-part-of-the-cores-rules) says what, and names
  the core rule (SPEC-10). To read a core rule, look up its ID in `docs/agt-webapp-rules.json` and open the core spec
  at the tag the app follows.

### 0.1 Where the spec lives

- **SPEC-1** The source of truth is the two files `agt-webapp-spec.md` (the app spec) and `agt-webapp-core-spec.md`
  (the core spec), always released together, in the
  [`agtdarkshadow04/agt_webapp_specification`](https://github.com/agtdarkshadow04/agt_webapp_specification)
  repository. Each spec release is an annotated tag `vX.Y.Z` on its `main` branch, with an entry in that repository's
  `CHANGELOG.md`. Released tags MUST NOT be moved or deleted. While a version is still `Unreleased`, the maintainer
  MAY tag release candidates `vX.Y.Z-rc.N` (N from 1) on `main`, so the core, the template and apps can build against
  the version before it is released. A release candidate MUST NOT be used on a live instance.
- **SPEC-2** Every app MUST keep a **pinned copy** of the spec version it follows at `docs/agt-webapp-spec.md`,
  byte-identical to `agt-webapp-spec.md` at that release tag. The core repository MUST pin both documents the same
  way; an app does not pin the core spec. An app MAY pin a release candidate (SPEC-1) only while it builds towards
  that version, and MUST pin the released tag before its own next release. The app's `AGENTS.md` MUST name the version
  and the tag (DOC-2). The copy MUST NOT be edited: the app's differences go in its deviations file (DOC-3), and
  changes to the rules go to the spec repository as a PR. Agents read the pinned copy, not the spec repository's
  `main`, so they follow the rules the app has actually adopted.
- **SPEC-3** Moving an app to a newer spec version MUST be a PR of its own in the app's repository. It MUST replace
  the copy and `docs/agt-webapp-rules.json` with the files from the new tag, update the version and tag in
  `AGENTS.md`, and update `docs/agt-app-profile.json` (SPEC-6): `specVersion`, and `features` checked against the new
  version's §0.2 table, which can add a tag for a feature the app already has. It MUST then either implement the new
  rules or list each unimplemented one in `docs/agt-deviations.json` with the status `to-fix` (DOC-3), and update that
  file's `specVersion`, checking every listed rule ID against the new rule index, and every listed section by its
  title, updating the number of a section that moved. An app MAY lag behind the newest spec (SPEC-7), but its
  `AGENTS.md` MUST always state which version it follows.
- **SPEC-4** **Changing this spec.** A change MUST be a PR in the spec repository that changes only the two spec
  documents and the files that go with them: `rules.json` (SPEC-5), `README.md`, `CHANGELOG.md`, `AGENTS.md`,
  `assets/`, `scripts/` and `.github/`. The PR MUST bump the spec version (separate from the apps' versions, which
  follow [§21](#21-versioning-and-releases)): major for a new or stricter MUST, minor for a new SHOULD/MAY or a new
  section, patch for clarifications. A MUST inside an optional feature (one an app MAY offer, such as MEM-11) binds
  only apps that offer it: adding the feature with its MUSTs is minor, while a new or stricter MUST in a feature that
  apps already offer is major. The PR MUST add a `CHANGELOG.md` entry, with upgrade notes for a major version
  (SPEC-8), and keep requirement IDs stable: it MUST NOT reuse or renumber an ID, and a removed rule MUST keep its ID,
  followed by `*Removed in X.Y.Z: <reason>.*` in place of its text, instead of being deleted. A rule MAY move from one
  document to the other with its ID. New design tokens, locales and registry entries MUST be added here first, then in
  apps. As with apps (VER-12), agents MUST create release tags only when the maintainer asks.

  **The test for a new MUST.** A PR that adds or tightens a MUST for apps, the core or libraries MUST describe a
  concrete case it prevents: what goes wrong, and where. The case MUST be harm to a user or operator (security,
  privacy, lost data, accessibility), a break in something apps share (a file format, a service, an operator's setup,
  the core and its connection points), or a visible difference between AGT apps in something every AGT app has.
  Without one, it is a SHOULD, a MAY, or an example.
- **SPEC-7** **Upgrades have no deadline.** An app MAY move to a newer spec version when it is ready. Two things do
  not wait for it: a security fix MUST NOT wait for a spec upgrade, and the core fixes only its current and its
  previous major version (CORE-4), so an app further behind has to upgrade to get the fix.
- **SPEC-8** **Upgrade notes.** Every major version's section of `CHANGELOG.md` MUST have `### Upgrade notes`,
  written for the agent that makes an app's upgrade PR (SPEC-3), in this shape:
  - One `####` group per change, headed by its name, its rule IDs in parentheses (a section number MAY join them)
    and the apps it applies to:
    `#### Footer (UI-18): every app`, `#### Local sign-in switch (IAM-13): apps with AGT sign-in and local members`.
  - In each group, a checklist (`- [ ] `) of the steps every such app takes, in order. Each step MUST name what to
    change: the files, symbols, settings or search strings to look for, and the rule ID where it is not the
    group's. A step MAY have plain sub-bullets for detail.
  - Then, where apps differ, `Per app:` and one bullet per app or set of apps (`- **AGT Dispatch:**`), each with its
    own checklist indented under it.
  - Prose MAY follow a checklist for context, such as the release level the change needs in an app (§21), but MUST
    NOT hold a step. Every list item at the top level except a per-app bullet, and every item directly under a
    per-app bullet, MUST be a checkbox. Steps MUST NOT come before the first group, and a group's general steps MUST
    NOT come after its `Per app:`. Numbered lists MUST NOT be used.

  `scripts/check_spec.py` MUST check this shape for every major version from 9.0.0 on.
- **SPEC-9** **Releases stay in step.** A spec version MUST NOT be tagged until `agt_webapp_core` has a release
  candidate that implements it, and a PR in `agt_webapp_template` passes its tests with that candidate. The final
  releases follow directly after the tag. When a version changes nothing they do, the PRs only update the version they
  follow. This covers final versions, not release candidates of the spec.
- **SPEC-10** **Rules that bind both.** A rule that needs something from the core and from the app's own code MUST be
  split: the core spec keeps the rule's ID and says what the core does, and the app spec has an `APP-N` rule that says
  what app code does and names the core rules in its label. Where it can, the core MUST enforce the app's part, by
  refusing to build or start, or with a test the app runs (PKG-7). `scripts/check_spec.py` MUST check that every `APP`
  rule names a core rule that exists.

### 0.2 Optional features and the rule index

Some rules apply only to apps that have an optional feature. Each such feature has a tag:

| Tag | An app has it if it … | Rules |
| --- | --- | --- |
| `uploads` | stores uploaded files (DATA-9) | §7.4, APP-12 |
| `members` | has member accounts | §9.4, APP-11 |
| `iam` | offers AGT sign-in | §9.5, APP-18 |
| `discord` | posts to Discord webhooks | §10.9, APP-16 |
| `email` | delivers alerts by email | §25.2 |
| `fetch` | fetches a public list | [§11.2](#112-fetching-a-public-list) |
| `embed` | has an embed page | [§11.3](#113-embeds) |
| `anonymous-writes` | accepts writes from anonymous visitors | [§11.1](#111-anonymous-input-and-altcha) |

Every other rule applies to every app, though it can still have clauses for one feature (e.g. "apps with members …").

- **SPEC-5** **Rule index.** The spec repository's `rules.json`, generated from both documents by
  `scripts/check_spec.py`, MUST list every rule: its `id`, `document` (`app` or `core`), `binds` (`app`, `core`,
  `both` for a core rule with an `APP` rule beside it, or `removed`; with `appRules` on such a core rule and
  `coreRules` on the `APP` rule, SPEC-10), `section` and `sectionTitle`, `level` (the strongest keyword it uses:
  `MUST`, `SHOULD` or `MAY`), `appliesTo` (the tags above, or `["all"]`), the `lines` it spans in its document and a
  one-line `summary`. It MUST also list every section: its `section`, `document`, `title`, `appliesTo`, the line of
  its `heading` and the lines of its `intro` (the text before its first rule or subsection, or `null`), because an
  introduction can bind too. Its `specVersion` is the version of both documents. Every app MUST keep the file from the
  tag it pins (SPEC-2) at `docs/agt-webapp-rules.json`, byte-identical, so agents can find the rules that apply to it
  (SPEC-6) and read only those lines: of the pinned copy for `app`, and of the core spec at the same tag for `core`.
  An agent that reads only some lines MUST also read §0 and the `intro` of every section whose rules it reads and of
  the section that contains it (§18 for §18.1). The index MUST NOT be read as the rules: the text of the documents is
  normative.
- **SPEC-6** **App profile.** Every app MUST keep `docs/agt-app-profile.json`, a JSON object with exactly these keys:
  `app`, its slug (NAME-1); `specVersion`, the version of its pinned copy (SPEC-2); and `features`, the tags of §0.2
  that the app has, sorted (`[]` if it has none). The list MUST name every feature the app has and no other. A rule or
  section intro applies to the app when its `appliesTo` in `docs/agt-webapp-rules.json` is `["all"]` or names a tag in
  `features`. The PR that adds or removes a feature MUST update `features`, and the PR that moves the app to a new
  spec version (SPEC-3) MUST update `specVersion` and check `features` against the new version's §0.2 table. For
  example:

  ```json
  {
    "app": "event-calendar",
    "specVersion": "9.0.0",
    "features": ["anonymous-writes", "iam", "members", "uploads"]
  }
  ```

  An agent can list the rules that the app's own code has to follow with `jq` (`binds` other than `app` gives the
  core's):

  ```bash
  jq --slurpfile p docs/agt-app-profile.json '.rules[] | select(.binds == "app" and (.appliesTo | any(. == "all" or
    IN($p[0].features[])))) | "\(.id) \(.lines[0])-\(.lines[1]) \(.summary)"' -r docs/agt-webapp-rules.json
  ```

## 1. Principles

1. **Self-hosted and self-contained.** An AGT app runs entirely on the operator's machine. No cloud services, no
   third-party CDNs, no telemetry, no outbound requests from the server. The exceptions are optional features, each
   off by default and limited to what its section allows: AGT sign-in (§9.5), Discord webhooks (§10.9), email alerts
   (§25.2) and fetching a public list ([§11.2](#112-fetching-a-public-list)).
2. **One operator, one admin.** Each instance has exactly one admin account, created on first run. An app MAY
   also have member accounts (§9.4), which never administer the instance.
3. **Secure by default.** Safe defaults that need no tuning; dangerous options do not exist.
4. **Config file wins.** What the operator writes in `config.yaml` cannot be overridden from the UI, the API,
   a restore or a migration.
5. **Boring, uniform technology.** Every app uses the same stack, layout and shared code, so an agent that knows one
   AGT app knows them all, and a feature or fix is built once.
6. **Recoverable.** Every instance can be backed up and restored from its admin dashboard.
7. **Accountable.** The admin can see what the server did (server log), what users did (audit log) and what needs
   attention (alerts).
8. **For a global community.** Every UI is accessible and available in all AGT locales.

### 1.1 Layers

| Layer | Holds | Changed in | May depend on |
| --- | --- | --- | --- |
| **Core** | What nearly every app needs, or what backups, security or the look depend on | `agt_webapp_core` | Nothing above it |
| **Libraries** | Optional features that at least two apps need: AGT sign-in, Discord, email alerts, the Markdown editor | `agt_webapp_core` | The core's connection points (§24.2) |
| **App code** | What makes sense in one app only | The app's repository | Libraries and the core |

- **LAY-1** **Direction.** A layer MUST NOT depend on a layer above it: the core MUST NOT name a library or an app,
  and a library MUST NOT depend on, or name, another library or an app.
- **LAY-2** **The app connects libraries.** Where one library needs something another part offers, the app MUST pass
  it in, for example the function that uploads an image to the Markdown editor.
- **LAY-3** **No edits from above.** App code MUST NOT change what a lower layer does except through its options and
  connection points. An app that needs something different proposes an option in `agt_webapp_core`.
- **LAY-4** **When unsure, start in the app.** A library MUST be for a feature that at least two apps need. Anything
  else SHOULD start as app code: moving it down a layer later is easy, and taking it back out of the core is hard.

## 2. Naming

- **NAME-1** Every app MUST have a unique slug: lowercase ASCII letters and digits, words separated by
  hyphens, without an `agt` prefix (e.g. `event-calendar`). Register it in the [app registry](#21-app-registry)
  before writing code.
- **NAME-2** Derived identifiers MUST use these forms:

  | Item | Form |
  | --- | --- |
  | GitHub repository | `agt_<app_snake>` |
  | npm package `name` | `agt-<app>` |
  | Environment variables | `AGT_<APP>_*` |
  | Session cookie | `agt_<app_snake>_session`; members: `agt_<app_snake>_member_session` (MEM-4) |
  | `localStorage` keys | `agt_<app_snake>_*` (e.g. `agt_<app_snake>_settings`) |
  | Docker Compose service / named volume | `<app>` / `<app>-data` |
  | Docker image | `agt-<app>:latest` |
  | Database tables | The app's own: `app_<name>`; a library's: `<owner>_<name>`; every other name, and `app_secrets`, is the core's (MIG-2) |
  | Backup file / manifest `format` | `agt-<app>-backup-<timestamp>.zip` / `agt-<app>-backup` |

- **NAME-3** Every app MUST use the same CSRF header: `x-agt-request: 1` (see SEC-5).

### 2.1 App registry

Each app has a unique default port, so several AGT apps can run on one host without changing configuration.
Add a row (next free port) when you create an app.

| Slug | Display name | Repository | Default port |
| --- | --- | --- | --- |
| `event-calendar` | AGT Event Calendar | `agtdarkshadow04/agt_event_calendar` | 8080 |
| `knowledge-base` | AGT Knowledge Base | `agtdarkshadow04/agt_knowledge_base` | 8081 |
| `trivia` | AGT Galactic Trivia | `agtdarkshadow04/agt_trivia` | 8082 |
| `htf-operations-log` | HTF Operations Log | `agtdarkshadow04/agt_htf_operations_log` | 8083 |
| `dispatch` | AGT Dispatch | `agtdarkshadow04/agt_dispatch` | 8084 |
| `screenshot-scanner` | AGT Screenshot Scanner | `agtdarkshadow04/agt_screenshot_scanner` | 8085 |
| `webapp-template` | AGT Web App Template | `agtdarkshadow04/agt_webapp_template` | 8086 |

## 3. Technology stack

- **STACK-1** Apps, the core and its libraries MUST use this stack. An app gets most of it through the core, which
  names the packages an app installs itself as peer dependencies (CORE-3). Adding a runtime dependency that is not
  listed here requires a reason in the PR description.

| Concern | Choice |
| --- | --- |
| Runtime | Node.js 26 LTS and npm 11.20 or newer within npm 11 (STACK-7), pinned with `"engines": { "node": ">=26.0.0 <27", "npm": ">=11.20.0 <12" }`; ESM only (`"type": "module"`) |
| Language | TypeScript (`~7.1`), `strict`, `noUnusedLocals`, `noUnusedParameters`, `noFallthroughCasesInSwitch` |
| Server | Fastify 5 with `@fastify/type-provider-typebox` and `@sinclair/typebox` |
| Server plugins | `@fastify/cookie`, `@fastify/rate-limit`, `@fastify/static`, `@fastify/multipart` (if uploads), `@fastify/swagger` |
| API description | OpenAPI 3.1, generated from route schemas (§6) |
| Database | SQLite via `better-sqlite3` (DATA-2) |
| Config parsing | `yaml` + TypeBox schema |
| Client | React 19 + Vite 8 (`vite` `^8.3`, `@vitejs/plugin-react` `^6.3`) |
| Markdown (if needed) | `react-markdown` + `remark-gfm` only (SEC-12) |
| Email alerts (if email) | A maintained SMTP package, chosen when the email library is built (MAIL-2) |
| Captcha (if anonymous writes) | `altcha` (widget) + `altcha-lib` (server) ([§11.1](#111-anonymous-input-and-altcha)) |
| ZIP (backups) | `yazl` (write) + `yauzl` (read) |
| Logging | `pino` (Fastify's logger) to stdout and the log store (§13) |
| Server bundle | `esbuild` (`^0.28`; Vite 8 needs 0.27 or newer) → `dist-server/index.mjs` |
| Tests | `node:test` + `node:assert/strict`; Fastify `inject()` for HTTP |
| Browser tests (dev only, TEST-6) | `@playwright/test` with Chromium; optionally `@axe-core/playwright` |
| Lint | `tsc -b` (no ESLint, no Prettier) |

The `engines` ranges MUST be exactly the release lines above, with an upper bound: a range without one (such as
`>=26.0.0`) also accepts Node.js 27 and every later major, none of which this spec version has reviewed. Moving to the
next LTS line is a major spec change (STACK-5). npm only warns about an `engines` mismatch unless `engine-strict` is
set, so the committed `.npmrc` sets it (PKG-3). Apps do not set `packageManager`, which only Corepack reads.

- **STACK-2** The client MUST NOT use a router library or a global state library (Redux, Zustand, …).
  Use React state, context and URL query parameters. An app with more than one public page MAY add a second
  Vite entry instead of a router.
- **STACK-3** Apps MUST NOT add a CSS framework (Tailwind, Bootstrap, …) or a component library. They MUST use plain
  CSS with the AGT design tokens (§15).
- **STACK-4** Apps MUST commit `package-lock.json` and install with `npm ci`.
- **STACK-5** **Supported versions.** The versions in STACK-1 are the release lines this spec version requires;
  raising one is a major spec change. Within them, apps SHOULD only use versions that their maintainers still fix:

  | Dependency | Supported means | Check |
  | --- | --- | --- |
  | Node.js | An Active or Maintenance LTS line that is not past its end-of-life date | [nodejs/Release schedule](https://github.com/nodejs/Release#release-schedule) |
  | Vite | The latest minor of a major that Vite still patches: the current major, or the latest minor of the previous or second-to-last major (the latter gets security patches only). Use a range that resolves to that minor, e.g. `^8.3` rather than `^8.0.0` | [Vite releases](https://vite.dev/releases#supported-versions) |
  | Other dependencies (TypeScript, Fastify, React, …) | The latest minor and patch of the major in use; maintainers rarely patch older lines | The package's release notes |

  A dependency whose required line is no longer supported is reported in the dependency review (STACK-6) and, if it
  is required by this spec, as an issue on the spec repository so the next major spec version can raise it.
- **STACK-6** **Dependency review.** Apps SHOULD review their dependencies:
  - in every release PR (VER-12): list the `package-lock.json` changes since the last release (new packages, major
    version changes) and the result of `npm audit --omit=dev`, in the PR description;
  - when a Node.js line changes LTS status (each April and October) and at least every six months: check each
    STACK-1 dependency against STACK-5, and record the result in an issue or the next release PR.

  Updating within the allowed ranges is a PATCH or MINOR release of the app (VER-4, VER-5); moving to a new major of
  a dependency follows the usual version rules for its effect on installations.
- **STACK-7** **Install scripts.** npm 11.20 and newer (bundled with Node.js 26) skips the install scripts of every
  dependency that `package.json` does not approve in `allowScripts`. Apps MUST record a decision for every dependency
  that has one, with `npm install-scripts approve <pkg>` or `npm install-scripts deny <pkg>`, so that `npm ci` behaves
  the same everywhere; `npm install-scripts ls` MUST list nothing. Approve `better-sqlite3` and `esbuild`: both ship
  prebuilt binaries and work even when denied, but their scripts are the fallback for a platform without one (the
  Dockerfile installs the build tools `better-sqlite3`'s `node-gyp rebuild` needs). Approve any other script only with
  a reason in the PR description.

## 4. Repository layout and shared code

- **REPO-1** Apps MUST use this layout. Files marked *(if …)* or *(optional)* exist only when needed. Everything else
  a running app needs comes from the core's packages (PKG-1), so there are no copies of it here.

```text
agt_<app_snake>/
├── AGENTS.md                 # agent guide (§20.2); CLAUDE.md contains only "@AGENTS.md"
├── CLAUDE.md
├── README.md                 # operator documentation (§20.1)
├── LICENSE
├── CHANGELOG.md              # release notes (§21.5)
├── docs/
│   ├── agt-webapp-spec.md    # pinned copy of the app spec the app follows (SPEC-2); never edited
│   ├── agt-webapp-rules.json # the rule index of both documents, from the same tag (SPEC-5); never edited
│   ├── agt-app-profile.json  # the app's slug, spec version and optional features (SPEC-6)
│   ├── agt-deviations.json   # the rules the app does not meet (DOC-3)
│   └── FILES.md              # (optional) the file map (DOC-2)
├── Dockerfile  docker-compose.yml  .dockerignore  .gitignore  .gitattributes  .npmrc   # from the template (PKG-5)
├── .env.example              # secrets/bootstrap only, documented
├── config.example.yaml       # every key, commented, with its default
├── deploy/Caddyfile.example  # TLS reverse proxy example
├── index.html                # public SPA entry
├── admin.html                # admin dashboard entry (noindex)
├── embed.html                # (if an embed) the embed page entry (EMB-1)
├── package.json  package-lock.json
├── tsconfig.json tsconfig.app.json tsconfig.node.json tsconfig.server.json
├── vite.config.ts
├── playwright.config.ts      # browser tests (TEST-6)
├── tests/e2e/                # *.spec.ts (TEST-6)
├── public/                   # the app's own static files, if any; the logo and fonts come from the core (UI-15)
├── server/
│   ├── index.ts              # entry: reads process.env and starts the core with the app's definition (APP-1)
│   ├── definition.ts         # the app's definition: everything it gives the core's connection points (§24.2)
│   ├── <area>.ts  <area>Routes.ts   # each area's service and its route table (APP-2)
│   ├── repository/           # the app's SQL, one module per area (APP-6)
│   ├── migrations/NNNN_<description>.sql   # the app's own list (MIG-1)
│   ├── listFetch.ts          # (if a fetched list) ListFetcher (§11.2)
│   ├── altcha.ts             # (if anonymous writes)
│   └── test/                 # *.test.ts (+ fixtures/)
└── src/
    ├── main.tsx  App.tsx     # public UI root
    ├── styles.css            # the app's own styles; imports the core's stylesheet first
    ├── translations.ts       # the app's public strings, all locales
    ├── components/           # the app's own components
    ├── lib/                  # framework-free logic + *.test.ts, shared with the server (REPO-3)
    ├── admin/                # main.tsx, the app's own *Panel.tsx tabs, i18n.ts, admin.css
    └── embed/                # (if an embed) main.tsx and the embed page (EMB-1)
```

- **REPO-2** `.gitignore` and `.dockerignore` MUST exclude `.env`, `.env.*` (except `.env.example`),
  `config.yaml`, `data/`, `dist/`, `dist-server/`, `.test-build/`, `test-results/`, `playwright-report/` and
  `node_modules/`.
- **REPO-3** Shared logic that both the server and the browser need (validation, API types, formatting)
  MUST live in `src/lib/` and be imported by the server. Never duplicate a validation rule.
### 4.1 Using the core

- **PKG-1** **One version.** An app MUST install the core, and each library it uses, as packages from one GitHub
  release of `agt_webapp_core`, by the URL of the release's files, so all of them have the same version.
  `package-lock.json` records their checksums. A release candidate (`-rc.N`) or a `0.x` version MUST NOT run on a live
  instance.
- **PKG-2** **Unedited.** An app MUST NOT patch, fork or copy code, styles or assets of the core or a library, nor
  reach into files a package does not export. A copy misses every later fix.
- **PKG-3** **npm.** The app's `.npmrc` MUST set `engine-strict=true` and `allow-remote=root`: npm 12 refuses packages
  from a URL without the second, which allows only packages the app itself lists.
- **PKG-4** **Updating the core** MUST be a PR of its own. It follows the core's upgrade notes, and the app's version
  bump follows what the update changes for the app's operators, API clients and users (§21.2), not the core's own
  number.
  - The spec version the app follows MUST have the same major version as the one its core release names (CORE-2).
- **PKG-5** **Files from the template.** Files that cannot live in a package (`Dockerfile`, `docker-compose.yml`, the
  entry pages, `.npmrc`, the CI workflow and the others the template lists) MUST start as the template's and change
  only where the template marks a place for the app. The core's file check compares them with the template of the core
  version the app uses and lists every difference; it MUST run in CI and list none. A new app MUST start from the
  template's latest release tag, not from its default branch, and follow the checklist in the template's README.
- **PKG-6** **Security fixes.** The app's CI MUST compare its core version with `security.json` on the core's `main`
  on every PR and once a week, and fail when the version is affected (CORE-4). GitHub can turn off scheduled runs in a
  quiet repository, so the issue the core's release opens in the app is the main warning. A listed fix MUST be
  released without waiting for other work (SPEC-7).
- **PKG-7** **Showing that it complies.** The core's own tests cover the core spec (CORE-1). An app MUST run the test
  suite the core ships for apps (CORE-5) against its own routes, tables, settings, translations and pages, as part of
  `npm run check`.

### 4.2 The app's part of the core's rules

Each rule here is the app's half of the core rules its label names (SPEC-10). The core does the rest.

- **APP-1** **Starting (SRV-1, SRV-3, SRV-8, CFG-2, CON-1, CON-2, CON-11).** `server/index.ts` MUST be the app's only
  file that reads `process.env`. It MUST pass the environment and the app's definition (§24.2) to the core, which
  reads the config file, checks everything and listens. App code MUST read configuration, secrets and state only from
  the `AppContext`, never from module-level variables.
- **APP-2** **Routes (SRV-12, API-1, API-2, API-10, API-11, MEM-6).** Every route of the app MUST be an entry of its
  route tables in `server/<area>Routes.ts`, with every field of SRV-12 that applies: the right `auth`, `writesData`,
  complete TypeBox schemas for what goes in and out, `operationId`, `tag` and `summary`. Paths and verbs MUST follow
  API-2, under `/api/admin/` for the Admin and `/api/member/` for members.
- **APP-3** **Public fields only (API-3).** A response visitors can read MUST have its own schema that lists only
  public fields. A missing item and one the reader may not see MUST get the same `404 not_found`.
- **APP-4** **Errors (API-6, SRV-5, I18N-6).** App code MUST signal a failure by throwing the core's `HttpError`, with
  a standard code where one fits. A code of the app's own MUST be in its definition, `snake_case`, with a string in
  every locale. The UI MUST show errors only through the core's error texts, never the English `message`.
- **APP-5** **Payloads (API-4, API-5, API-7, API-8).** The app's own JSON MUST use camelCase names, UUIDv4 IDs and UTC
  times ending in `Z`, and a list that users or time can grow MUST be paged with the core's cursors.
- **APP-6** **Data (SRV-4, DATA-3, DATA-6, DATA-7, DATA-8, MIG-1, MIG-2, MIG-4, CON-7).** The app's SQL MUST live in
  `server/repository/`, parameterized. Its tables MUST be created only by its own migration list (MIG-1), touch only
  its own tables (MIG-2), and use UUIDv4 IDs, UTC text times, and `created_at` and `updated_at`. A migration that
  rebuilds a table MUST say so (MIG-4). Its definition MUST list the tables a restored backup needs (CON-7).
- **APP-7** **Data writes (BAK-8).** Every write to the main database or `uploads/` MUST run in the core's
  `withDataWrite()`, which a route gets from `writesData: true` and a job from its registration. A repository function
  that writes MUST call the core's check, so a write outside it fails in tests instead of slipping past a backup. Slow
  work, such as a request to another server, MUST happen before the data write (`prepare`).
- **APP-8** **Settings (CFG-4, CFG-5, CFG-6, CFG-10).** The app's `config.yaml` groups and dashboard settings MUST be
  in its definition, each with a schema that states its range, a default and a description, and documented in
  `config.example.yaml`. A key that holds a secret MUST NOT exist. Only settings visitors may see go in the public
  settings.
- **APP-9** **Secrets and the server log (SEC-8, LOG-7, LOG-9, SRV-6).** App code MUST NOT write a password, token,
  cookie, key, request body, IP address or content to a log, a response, an alert or an error message. It MUST log
  through the core's logger with a `source`, never with `console`.
- **APP-10** **Audit details (LOG-11, LOG-14).** Every state-changing route of the app MUST set `request.audit` with
  the target and a summary: names, changed field names and counts, never field values, text or secrets. A GET route
  that downloads or exports private data MUST have `audit: true`.
- **APP-11** **Who may do what (AUTH-9, MEM-1, MEM-2, MEM-5, MEM-7, CON-5, CON-8, CON-12).** The app's definition MUST
  give its roles from least to most powerful and say whether it uses security levels. Every member route MUST check
  the role with `roleAtLeast()` on the server, and every read of restricted content MUST check the reader's level in
  the query, whatever the UI hides. The definition MUST say what happens to a deleted member's content (CON-8), and
  the README MUST too. Role and level checks MUST have tests.
- **APP-12** **Uploads (SEC-9, UPL-2, UPL-4, UPL-5, CON-6).** The app MUST tell the core which of its content uses
  which upload, in the same transaction as the content, and who may read it (CON-6). It MUST NOT serve an upload any
  other way.
- **APP-13** **Content and links (SEC-11, SEC-12, SEC-13).** The app MUST show Markdown only through the core's
  renderer and user-supplied links only through its link check. `dangerouslySetInnerHTML` MUST NOT be used.
- **APP-14** **Network and headers (SEC-1, SEC-2, SEC-6, SEC-14, CON-9).** App code MUST NOT make an outbound request,
  except a `ListFetcher` (§11.2), nor load anything from another site except external images in Markdown. It MUST NOT
  set a security header or a CORS header; only an embed page changes its framing, through CON-9.
- **APP-15** **Rate limits (SEC-7).** Every route of the app that visitors can write to, or that takes an upload, MUST
  name its limit.
- **APP-16** **Discord messages (DSC-1, DSC-3, DSC-8).** The app MUST declare each webhook and each message it sends,
  and list both in its README. A message MUST hold only what a visitor may read. A staff message about anything else
  holds at most its kind, level, category and a link.
- **APP-17** **Alerts (ALR-1, ALR-2, ALR-4).** App code MUST raise an alert only for a problem the Admin has to act
  on, declared in its definition with its start and an end that always comes (ALR-1), and with text that holds no
  content, names, addresses, secrets or raw errors.
- **APP-18** **AGT sign-in (IAM-7, IAM-12).** The app MUST give the library its default role and an example
  `iam.roleMap` for its roles, and its README MUST have the IAM-12 section.
- **APP-19** **Calls and state in the browser (FE-2, FE-3, FE-4, FE-5).** App code MUST call the API only through the
  core's client, MUST NOT keep server data in the browser, MUST use query parameters on `/` for deep links, and MUST
  show loading, success and error for every load and change.
- **APP-20** **Forms (FE-6, FE-8, A11Y-5).** Forms MUST use the core's fields and check with the same functions in
  `src/lib/` as the server.
- **APP-21** **The shared look (UI-1, UI-4, UI-9, UI-10, UI-11, UI-12, UI-13, UI-16, UI-19, FE-7).** The app MUST use
  the core's components and classes for everything they cover, and MUST NOT restyle them, redefine a token or bring
  its own version of one. Its own CSS comes after the core's stylesheet, colours only from tokens, and works from 300
  px. The app chooses the content: which chips, fields and actions exist. A part it has no use for, it leaves out.
- **APP-22** **Page frame (UI-5, UI-7, UI-8, UI-17, UI-18).** The app MUST put its pages in the core's public and
  admin layouts, and gives them only its product name, its own header buttons, menu entries, footer links and admin
  tabs.
- **APP-23** **Entry pages (FE-1, UI-2, UI-3, UI-15).** `index.html`, `admin.html` and `embed.html` MUST load
  `/theme.js` first with the app's own settings key (UI-2), and have the FE-1 meta tags. The README's Credits MUST
  name the bundled fonts as UI-15 says.
- **APP-24** **Accessibility (A11Y-1, A11Y-2, A11Y-3, A11Y-4, A11Y-6).** The app's own pages MUST meet WCAG 2.2 AA in
  both themes: every dialog through the core's `useDialog`, every icon button with a translated name, every status
  change announced, text sized in `rem`, and any new colour pair checked first.
- **APP-25** **Translations (I18N-1, I18N-2, I18N-3, I18N-5).** Every string the app shows MUST come from
  `src/translations.ts` or `src/admin/i18n.ts`, complete in all ten locales in the same PR, and dates and numbers from
  the core's formatters.
- **APP-26** **Preferences (I18N-4, PRF-2, PRF-3, PRF-4).** The app MUST declare its own preferences with the
  validator its Settings dialog uses, whether it shows times, and any older export format it still reads. Its README
  MUST list the fields of its entry in the file.
- **APP-27** **Portal codes (UI-14).** Portal codes MUST be shown only with the core's portal code component, which
  adds the hexadecimal text.
- **APP-28** **What the README and upgrade notes say (AUTH-6, AUTH-7, UPL-7, UPL-8, MEM-9, MEM-11, SEC-4, DSC-4,
  BAK-2, BAK-4, BAK-5, BAK-11, BAK-17, LOG-17, LOG-23, ALR-8, MAIL-1).** The app's README MUST carry the operator
  texts these rules ask for, in the sections of DOC-1, and its upgrade notes (VER-9) those of UPL-8 and BAK-17. A rule
  of a feature the app does not have asks for nothing.
- **APP-29** **Moving to the core (ADO-1, ADO-2, ADO-3, ADO-4, ADO-5, MIG-5).** An app with an existing database MUST
  write its one adoption step, and another for its log store, keep the old migrations both start from, and give the
  ADO-3 steps for going back in its upgrade notes. An app that gives a feature to a library MUST write the handover
  migration.
- **APP-30** **Tests (API-13, TEST-4).** The app MUST test its own routes, access rules, migrations and restore checks
  with the helpers the core ships (PKG-7).
- **APP-31** **The Markdown editor (UI-20).** An app with the editor library MUST pass it only the text, what Save and
  Close do, and the upload function. Its own steps, such as **Submit for review**, MUST be buttons of its Title Bar.

## 11. Optional features in app code

No library offers these features yet, because only one app needs each (LAY-4). An app that has one builds it in its
own code, on the connection points of the core, and MUST follow that feature's section. An app without it skips the
section.

### 11.1 Anonymous input and ALTCHA

- **ALT-1** Any endpoint that accepts writes from anonymous visitors (submissions, reports, contact forms)
  MUST require a self-hosted ALTCHA proof-of-work solution **and** a rate limit (SEC-7). Apps with no
  anonymous writes MUST NOT include ALTCHA.
- **ALT-2** Server: `GET /api/altcha/challenge` MUST issue challenges with `altcha-lib` (SHA-256, cost and TTL from
  `altcha.*`). The HMAC key MUST be generated once (32 random bytes) **at startup**, after migrations and before the
  server listens, if the app has none yet, and again in a restore (BAK-4 step 5) if the restored data has none,
  through the core's function for generated secrets (CON-11, SEC-8); requests only read it, so `GET
  /api/altcha/challenge` never writes the main database. It MUST NOT be read from `config.yaml` or the environment.
  Each solved challenge MUST be accepted **once** (atomically insert each used challenge ID with its expiry into an
  `app_altcha_used` table and purge expired rows); expired challenges MUST be rejected with `400 captcha_failed` and a
  message telling the user to verify again.
- **ALT-3** Client: the `altcha` widget MUST be bundled and lazy-loaded only when the form opens; its
  proof-of-work worker MUST be a same-origin bundled worker (`worker-src 'self'`). It MUST be styled with the
  `--altcha-*` variables mapped to AGT tokens, and MUST NOT be loaded from a CDN.
- **ALT-4** Anonymous submissions MUST NOT ask for email addresses or other personal data beyond what the
  feature strictly needs. If an identifier is needed, it MUST be the submitter's Traveller Name, shown only to
  the admin. Anonymous content MUST be stored as `pending` and be public only after admin approval in a
  **Moderation queue** tab (Approve / Reject / Edit).
- **ALT-5** When the admin turns the feature off (`<feature>.enabled: false`), the server MUST reject the writes
  and challenge requests with `403 <feature>_closed`, and the UI MUST show that the feature is closed instead of
  hiding it silently.

### 11.2 Fetching a public list

An app MAY keep a list (for example the AGT civilization directory) in step with a public file another AGT service
publishes. The fetch is optional, **off by default** in the sense that nothing is fetched until the Admin asks or
turns a schedule on, and an app that offers it MUST follow all of this section. A list is data, never code or
markup.

- **FET-1** **Configuration.** Each list MUST have a short name `<list>` (`civilizations`).
  - `<list>.sourceUrl` MUST be set only in `config.yaml` (CFG-5): an `https://` URL (`http://` only to a loopback
    host, for tests), without credentials or a fragment. A query is allowed. An invalid value MUST refuse startup
    (CFG-3). The app MAY default to the AGT service's own address; the README then MUST name it.
  - An empty `sourceUrl` (`''`) MUST turn fetching off: no route or job fetches, and the Admin's list says so. Without
    a default address, an unset `sourceUrl` does the same.
  - `<list>.timeoutSeconds` (1–30, default 10) and `<list>.maxBytes` (1024–10485760, default 1048576) MUST be set
    only in `config.yaml`.
  - `<list>.syncIntervalHours` (CFG-6, 0–168, default `0`) MUST be dashboard-editable; `0` means only when the Admin
    asks.
- **FET-2** **The client.** `server/listFetch.ts` MUST export `ListFetcher`, built from the `AppContext` so tests can
  point it at a fake server (FET-7).
  - It MUST send one `GET` per fetch with Node's built-in `fetch`: no cookies, no credentials, no `Authorization` or
    API key, and only an `accept` header for the expected type.
  - It MUST use `redirect: 'error'` and `AbortSignal.timeout(<list>.timeoutSeconds * 1000)`, and read at most
    `<list>.maxBytes`; a larger answer MUST fail the fetch. A status other than `200`, or a media type other than the
    ones the app expects (e.g. `text/csv`, `text/plain`, `application/json`), MUST fail it too. The client MUST NOT
    retry.
- **FET-3** **Parsing.** The answer MUST be checked as text (valid UTF-8, no NUL bytes, a BOM ignored), parsed in
  memory by the app's own parser in `src/lib/` (e.g. the RFC 4180 reader of `src/lib/csv.ts`), and every entry MUST be
  checked with the same validators as an entry the Admin types (REPO-3). A list with more entries than the app allows,
  or any entry that fails, MUST fail the fetch. Entries MUST be stored and shown as plain text: never as HTML or
  Markdown, and never followed as links unless they pass SEC-13.
- **FET-4** **Applying.** The changes MUST be computed outside the data write and applied in one data write (BAK-8);
  a failed fetch or parse MUST change no entry. The fetch status of FET-6 MUST be recorded either way, in a short data
  write of its own.
  - A fetch MUST NOT change **what users see**, so the remote service cannot publish into the app:
    - an entry the fetch adds MUST NOT be offered to users until the Admin selects it; the Admin's list marks it as
      new;
    - a change to an entry already stored (any field users see) MUST be held as a proposed change, shown on the
      Admin's list, until the Admin accepts it. An app whose key is the entry's whole visible content (e.g. a name and
      nothing else) has no such changes: a renamed entry arrives as a new entry, and the old one is no longer listed.
  - A fetch MUST NOT delete an entry or change one the Admin added by hand. An entry the list no longer has MUST be
    marked as no longer listed, and the Admin decides what happens to it.
  - Entries MUST be matched by a key the app documents (e.g. the name, NFC-normalized and lowercased).
- **FET-5** **Triggers.** A fetch MUST run only:
  - when the Admin asks: `POST /api/admin/<list>/sync` (an admin route, CSRF, the `adminUploads` rate limit,
    `writesData: true`), which answers with the fetch's result; or
  - from a job every `<list>.syncIntervalHours` hours while that setting is above 0, through the app's job runner,
    never during a restore (BAK-8).

  Both MUST make the request and parse the answer **before the data write and outside the write lock**, as IAM-6 does
  for AGT IAM, so a slow source never holds other writes, a backup or a restore (BAK-8); only applying the changes and
  recording the status are data writes. At most one fetch of a list MAY run at a time; the route MUST answer `409
  fetch_running` while one runs. While fetching is off (FET-1) the route MUST answer `409 fetch_unavailable` and the
  job MUST do nothing.
- **FET-6** **Status and logging.** The Admin's list MUST show the last attempt, the last success, what it added,
  proposed and marked, and the reason code of the last failure (`timeout`, `network`, `http_<status>`, `too_large`,
  `media_type`, `invalid_text`, `invalid_entries`), all stored in the main database (FET-4). The server log (source
  `fetch`) MUST record each fetch: `info` with the counts, or `warn` with the reason code; never the answer's body.
  The sync route MUST be audited (LOG-11) with the counts.
- **FET-7** **Tests** MUST run against a fake server on a loopback port and cover: the URL check at startup, redirects
  refused, the timeout, the size limit, wrong status and media type, invalid text and entries (no entry changes, the
  status is recorded), new entries not offered until selected, changed entries held until accepted, entries never
  deleted, hand-added entries untouched, the request made outside the write lock, one fetch at a time, an empty
  `sourceUrl` turning fetching off, the job off by default and never during a restore.

### 11.3 Embeds

An app MAY offer one **embed page**: a read-only view of public content that other websites show in an `<iframe>`,
such as a list of headlines. It is the one page another site may frame, and only on the origins the operator
allows. An app with an embed MUST follow all of this section.

- **EMB-1** **The page.** The embed MUST be a third Vite entry, `embed.html` → `src/embed/main.tsx` (FE-1), served at
  exactly `/embed`. The built `embed.html` MUST NOT be served under its own name: `/embed.html` and `/embed/` answer
  `404 not_found` (or a redirect to `/embed`, which keeps SEC-1 and SEC-2).
  - It MUST show only what a visitor may read (API-3), through public `auth: 'none'` API reads that never read a
    cookie. It MUST NOT have sign-in, forms, settings or controls that change anything, and MUST NOT use
    `localStorage`.
  - Every link in it MUST open the app in a new tab (`target="_blank"`, `rel="noopener noreferrer"`).
  - Its `theme` option MUST take `auto` (the default), `dark` and `light`, set as `data-theme` on `<html>` before the
    first paint by `/theme.js` (UI-2), loaded first in the `<head>` of `embed.html` with `data-query-option="theme"`
    instead of a settings key, so it reads only the query and never storage:

    ```html
    <script src="/theme.js" data-query-option="theme" data-theme-map="transparent=dark"></script>
    ```

    An app MAY add values of its own (e.g. AGT Dispatch's `transparent`), but `data-theme` MUST only ever be
    `auto`, `dark` or `light`: each added value MUST be mapped to one of these in `data-theme-map` (e.g.
    `transparent=dark`), and `src/embed/main.tsx` MUST carry the extra value in an attribute of the app's own (e.g.
    `data-embed-theme="transparent"`). An app without values of its own leaves `data-theme-map` out.
  - Its query options (for example `count`, `category`, `theme`) are read in the browser: an invalid value MUST fall
    back to its default rather than breaking the page, and the API reads it calls check their query as any route
    does (API-10). `lang` picks a locale (I18N-1); otherwise the
    browser's language. Its strings MUST be translated (§17).
  - It MUST work from 280 px wide, meet WCAG 2.2 AA (§16) and have `<meta name="robots" content="noindex">`.
- **EMB-2** **Framing.** `embed.allowedOrigins` MUST be set only in `config.yaml` (CFG-5): a list of origins,
  `https://host` or `https://host:port`, where a host MAY start with `*.` to allow its subdomains (not the domain
  itself), or the single entry `*` for any origin. `http://` MAY be used only for a loopback host. An
  invalid entry MUST refuse startup (CFG-3).
  - The default MUST be `[]` or AGT's own sites (`https://nms-agt.com`, `https://*.nms-agt.com`); with AGT's sites,
    the README MUST tell other operators to set their own list.
  - While the list is not empty, the HTML document of `GET /embed` (and `HEAD`), and no other path, MUST replace
    `frame-ancestors 'none'` in its CSP with
    `frame-ancestors <origins>` (or `*`), and that document MUST NOT have `X-Frame-Options`. Every other directive
    and header of SEC-1 to SEC-3 MUST stay. While it is empty, `/embed` MUST keep SEC-1 and SEC-2 unchanged and cannot
    be framed.
  - Every other response, the embed's own scripts, styles and API reads included, MUST keep SEC-1 and SEC-2
    unchanged.
- **EMB-3** **Tests** MUST cover: the `/embed` headers with an empty list, a list and `*`; `/embed.html` and `/embed/`
  not served as the embed; every other response unchanged; invalid origins refusing startup; no cookie read by the
  embed's reads and no member-only content in it; invalid query options; the browser checks of TEST-6 (axe, 280 px,
  links in a new tab).

## 18. Deployment

Apps are installed with Docker Compose. Installation instructions assume Ubuntu 24.04 or 26.04 LTS, or Debian 12 or
13, and MUST be documented in `README.md` and kept working. The files of this section come from the template (PKG-5).

### 18.1 Docker Compose

- **DEP-1** The `Dockerfile` MUST follow this template (two stages; adjust `<APP>`):

  ```dockerfile
  # syntax=docker/dockerfile:1
  FROM node:26-bookworm-slim AS build
  RUN apt-get update \
    && apt-get install -y --no-install-recommends python3 make g++ \
    && rm -rf /var/lib/apt/lists/*
  WORKDIR /app
  COPY package.json package-lock.json ./
  RUN npm ci
  COPY . .
  RUN npm run build && npm prune --omit=dev

  FROM node:26-bookworm-slim AS runtime
  ENV NODE_ENV=production \
      AGT_<APP>_CONFIG_FILE=/app/config.yaml \
      AGT_<APP>_SERVER_HOST=0.0.0.0
  WORKDIR /app
  COPY --from=build --chown=node:node /app/package.json ./
  COPY --from=build --chown=node:node /app/node_modules ./node_modules
  COPY --from=build --chown=node:node /app/dist ./dist
  COPY --from=build --chown=node:node /app/dist-server ./dist-server
  RUN mkdir -p /app/data && chown node:node /app/data
  USER node
  VOLUME ["/app/data"]
  EXPOSE <port>
  HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD node -e "fetch('http://127.0.0.1:<port>/api/health').then((r) => process.exit(r.ok ? 0 : 1), () => process.exit(1))"
  CMD ["node", "dist-server/index.mjs"]
  ```

- **DEP-2** `docker-compose.yml` MUST follow this template:

  ```yaml
  services:
    <app>:
      build: .
      image: agt-<app>:latest
      restart: unless-stopped
      # Plain HTTP only, so the port is published on this host's loopback interface only (SEC-4).
      # Put a TLS-terminating reverse proxy in front (README: TLS and reverse proxies) and set
      # server.trustProxy. Publish on another interface only if that proxy runs on another machine.
      ports:
        - "127.0.0.1:<port>:<port>"
      env_file:
        - path: .env
          required: false
      volumes:
        - <app>-data:/app/data
        - ./config.yaml:/app/config.yaml:ro
      read_only: true
      tmpfs:
        - /tmp
      security_opt:
        - no-new-privileges:true
      healthcheck:
        test: ["CMD", "node", "-e", "fetch('http://127.0.0.1:<port>/api/health').then((r) => process.exit(r.ok ? 0 : 1), () => process.exit(1))"]
        interval: 30s
        timeout: 5s
        start_period: 15s
        retries: 3

  volumes:
    <app>-data:
  ```

  Because `./config.yaml` is bind-mounted, the README MUST tell operators to create it
  (`cp config.example.yaml config.yaml`) before the first `docker compose up`.
- **DEP-3** *Removed in 9.0.0: SQLite is the only database engine (DATA-2).*

- **DEP-4** `.env.example` MUST document each variable with comments, including the first-run instructions:

  ```dotenv
  # <App Name> secrets and bootstrap values (.env)
  # Copy to .env. Never commit .env; it is never included in backups.

  # Temporary setup password, used ONLY on first run to create the single admin
  # account at /admin. It does not become the admin password.
  # After creating the admin account, REMOVE this line and restart
  # (docker compose up -d).
  # While it is still set, the server logs a warning at every start.
  AGT_<APP>_SETUP_PASSWORD=

  # Apps with AGT sign-in only: the API key AGT IAM gave this installation's App ID
  # (README, AGT sign-in). Leave it out while AGT sign-in is off.
  # AGT_<APP>_IAM_API_KEY=

  # Apps with Discord webhooks only: each webhook's URL (README, Discord; DSC-1).
  # Leave them out while Discord is off.
  # AGT_<APP>_DISCORD_<NAME>_WEBHOOK_URL=

  # Apps with email alerts only: the password of the SMTP account (README, Email alerts; MAIL-1).
  # AGT_<APP>_SMTP_PASSWORD=
  ```

- **DEP-5** The README's upgrade steps (VER-13) MUST be: read the CHANGELOG upgrade notes and download a backup, then
  `git fetch --tags && git checkout vX.Y.Z && docker compose up -d --build`. Migrations run at startup. Install
  instructions MUST likewise check out the latest release tag after `git clone`.
- **SEC-15** The container MUST run as the non-root `node` user with `read_only: true`, `tmpfs: /tmp`, `security_opt:
  no-new-privileges:true`, and only the data volume writable.

### 18.2 Local installation (removed)

AGT apps are installed with Docker Compose only (§18.1). No instance used the systemd method.

- **DEP-6** *Removed in 9.0.0: Docker Compose is the only installation method (§18).*
- **DEP-7** *Removed in 9.0.0: Docker Compose is the only installation method (§18).*
- **DEP-8** *Removed in 9.0.0: Docker Compose is the only installation method (§18).*
- **DEP-9** *Removed in 9.0.0: Docker Compose is the only installation method (§18).*

### 18.3 TLS reverse proxy

- **DEP-10** `deploy/Caddyfile.example` MUST follow this template:

  ```caddyfile
  <app>.example.org {
      reverse_proxy 127.0.0.1:<port>
  }
  ```

  The README MUST say that, with a proxy, the operator sets `server.trustProxy` to the address the app sees the proxy
  connect from: the Docker network's gateway, or the proxy container's address or CIDR. Keep `session.secureCookie:
  auto`. The defaults (SEC-4) already suit a proxy on the same host. Only if the proxy runs on another machine, set
  the published address in `docker-compose.yml` to an interface that proxy can reach, and restrict that port to the
  proxy's address with a firewall.

## 19. Testing and tooling

- **TEST-1** `package.json` scripts MUST be:

  | Script | Command |
  | --- | --- |
  | `dev` | `vite` (proxies `/api` to the server port) |
  | `dev:server` | `npm run build:server && node dist-server/index.mjs` |
  | `build` | `npm run build:client && npm run build:server` |
  | `build:client` | `tsc -b && vite build` |
  | `build:server` | `esbuild server/index.ts --bundle --platform=node --target=node26 --format=esm --packages=external --loader:.sql=text --outfile=dist-server/index.mjs` |
  | `start` | `node dist-server/index.mjs` |
  | `lint` | `tsc -b --pretty false` |
  | `test` | `npm run test:client && npm run test:server` |
  | `test:client` | esbuild `src/lib/*.test.ts` → `.test-build/client`, then `node --test` |
  | `test:server` | esbuild `server/test/*.test.ts` → `.test-build/server`, then `node --test --test-concurrency=1` |
  | `check` | `npm run lint && npm test && npm run build` |

  Every app MUST also have `test:e2e` (`npm run build && playwright test`, TEST-6). It is not part of `check`,
  because it needs a browser, which `npm ci` does not install (TEST-6).
- **TEST-2** `npm run check` MUST pass before every commit and in CI. CI MUST also run `npm run test:e2e` (TEST-6).
- **TEST-3** Client tests MUST run in plain Node without a DOM, stubbing `globalThis.window` / `localStorage` where
  needed. Server tests MUST use the core's `createTestServer()`, which creates a temp data dir, a cheap ALTCHA cost,
  and returns `{ app, context, close() }`; tests call `app.inject()` and MUST close servers in `after()`.
- **TEST-5** A test MUST NOT be skipped, disabled or weakened to make a change pass.

### 19.1 Acceptance tests

`npm run check` tests the server and shared logic. The rules below cover what it cannot: the UI in a real browser,
accessibility, the installation, and upgrades. Each MUST pass before every release; the release PR records the results
(VER-12).

- **TEST-6** **Browser tests.** Apps MUST have a Playwright suite in `tests/e2e/*.spec.ts`, run by
  `npm run test:e2e` in CI and before every release. Playwright's `webServer` starts the built server
  (`node dist-server/index.mjs`) with a temporary data directory, a test `config.yaml` and a setup password, so
  each run starts from first run. Chromium is enough.
  - **Browser install.** `npm ci` installs `@playwright/test` but no browser. CI MUST install Chromium and its
    system libraries before `npm run test:e2e`, with the Playwright version from `package-lock.json`: either run
    `npx playwright install --with-deps chromium` (it uses the project's Playwright; `--with-deps` installs the
    Linux libraries with `apt` and needs root or `sudo`), or run the job in the official image
    `mcr.microsoft.com/playwright:v<version>-noble` whose `<version>` equals the locked `@playwright/test` version.
    The README's Development section gives the same `npx playwright install --with-deps chromium` command for local
    runs.
  - **One worker.** The suite shares one server and one data directory, and its tests change that state (first-run
    setup, created content). `playwright.config.ts` MUST set `workers: 1` and `fullyParallel: false`, unless the app
    gives every worker its own server, port and data directory. The first-run setup runs once, as a Playwright setup
    project that the other projects list in `dependencies`, and saves the signed-in state with `storageState`; no
    other test relies on the order of files.
  - **Config.** `playwright.config.ts` sets `webServer` to `{ command: 'node dist-server/index.mjs', url:
    'http://127.0.0.1:<port>/api/health', reuseExistingServer: false }` with the test environment, uses
    `forbidOnly: !!process.env.CI`, and keeps traces off by default (`trace: 'retain-on-failure'` at most).

  The suite covers at least:
  - both entries (`/` and `/admin`) load with no console errors and no CSP violations (listen for `console` and
    `securitypolicyviolation`);
  - first-run setup and admin sign-in through the UI (AUTH-5);
  - every dialog: it opens from the keyboard, Tab stays inside it, Escape closes it, and focus returns to the opener
    (A11Y-2);
  - accessible names: every button and input is found by role and name (`getByRole(…, { name })`), and an automated
    check such as `@axe-core/playwright` with the WCAG 2.2 AA rules reports no violations on each page and in each
    dialog, in the dark and the light theme (A11Y-1, A11Y-3, A11Y-5);
  - the theme (UI-2): each choice in the Settings dialog changes `data-theme` at once; with **Automatic**, the page
    follows the browser's `colorScheme`; with **Light** stored, `colorScheme` set to `dark` and the app's bundle
    blocked (`page.route` aborting its `/assets/*.js`), both entries still load with `data-theme="light"` and the
    light `--bg`, so `/theme.js` alone applies the choice (and the same with **Dark** and `light`); in an app with an
    embed, `/embed?theme=dark` with `colorScheme` `light` and the bundle blocked loads dark, and so does each value in
    its `data-theme-map` that maps to `dark`;
  - no horizontal page scroll (`scrollWidth <= innerWidth`) at 300, 520, 640, 760 and 1180 px wide, and at 300 px
    with the 2× font scale (UI-12, A11Y-6);
  - status messages appear in a `role="status"` or `aria-live` region (A11Y-4);
  - in apps with uploads, the Images tab (UPL-4) and, where members upload, the **My images** page (UPL-5): deleting
    an image and removing unused images, each after its confirmation;
  - exporting and importing preferences (PRF-5);
  - the footer (UI-18) and, where the app uses them, the shared parts (UI-19).

  The core's own browser tests check its components and dashboard tabs once (CORE-1). An app's suite covers its own
  pages and dialogs in full, and the core's as far as this list names them.
- **TEST-7** **Manual accessibility check.** Before every release, a person MUST check what automated tests
  miss, and tick this list in the release PR:
  - every public and admin flow works with the keyboard alone, with a visible focus indicator;
  - a screen reader (NVDA with Firefox, or VoiceOver with Safari) announces the main flows, dialogs and status
    messages sensibly;
  - any colour pair added since the last release meets the A11Y-1 contrast ratios;
  - the UI works at 200 % browser zoom and at the 2× font scale, and with `prefers-reduced-motion` on (UI-11);
  - every locale renders, including Thai, Chinese, Hindi and Japanese in the fallback fonts (UI-3).
- **TEST-8** **Installation smoke test.** Before every release, the installation MUST be run from a clean checkout of
  the release commit, following the README exactly:
  - **Docker Compose** (DEP-1, DEP-2): create `config.yaml` and `.env` with a setup password,
    `docker compose up -d --build`, wait until `docker compose ps` reports the service `healthy`, then check that
    `curl -fsS http://127.0.0.1:<port>/api/health` succeeds, that `/api/setup/status` reports
    `{ adminExists: false, setupPasswordConfigured: true }`, and that the port is published on `127.0.0.1` only
    (SEC-4). Finish with `docker compose down -v`.
  - **Behind a proxy** (AUTH-8, DEP-10): a server test (part of TEST-4) MUST check that with `server.trustProxy` set,
    a request from the proxy address with `X-Forwarded-Proto: https` gets a session cookie with `Secure`, and that
    without `trustProxy` the header is ignored.
- **TEST-9** **Upgrade and rollback test.** Before every release except an app's first, the upgrade from the previous
  release tag MUST be tested with Docker Compose, following the README (VER-13): install the previous tag, complete
  setup, create sample data (at least one of each resource and one upload) and download a backup; upgrade to the
  release commit as *Upgrading* says (and as the upgrade notes say, for a major version); check that the data is
  intact, the migrations ran (server log) and the dashboard shows the new version (VER-2); then roll back as *Rolling
  back* says and check that the previous version runs with the restored data.

Backups under concurrent writes and failures during a restore are covered by server tests (TEST-4, BAK-8 to BAK-11).

## 20. Documentation

### 20.1 README.md (for operators)

- **DOC-1** `README.md` MUST start with the title, the AI disclosure line, verbatim (`> **AI Disclosure:** This
  software was created using generative AI.`), with nothing added that claims human review or any other verification,
  a one-paragraph description and the self-hosting guarantees (no cloud, no CDNs, no outbound requests except the
  optional features of SEC-14 the app has, while they are on (IAM-12, DSC-3, MAIL-1, FET-1), where data lives). Then
  these sections, in order:
  1. **Contents**
  2. **Installation**: *Docker Compose* (§18.1), checking out a release tag, *TLS and reverse proxies*, *Upgrading*
     (read the upgrade notes in `CHANGELOG.md`, back up, check out the new tag) and *Rolling back* (VER-13)
  3. **First run** (AUTH-5/6, including removing the setup password and restarting)
  4. **Configuration reference**: sources, precedence, table of config-file-only keys, table of
     dashboard-editable keys (key, default, description)
  5. **Admin dashboard**: one bullet per tab; what raises an alert, how to have alerts delivered, and that an app that
     is down or refuses to start sends none, so an outside monitor needs to check `/api/health` (ALR-8)
  6. App-specific sections (features, imports), and **Members** (MEM-1) and **AGT sign-in** (IAM-12) when the app has
     them; **Discord** (the webhooks, their variables and every message each sends, DSC-3), **Email alerts** (the SMTP
     settings, MAIL-1); the fetched list (its source and what a fetch changes, FET-4) and the **Embed** (the
     `<iframe>` code, its options and `embed.allowedOrigins`, EMB-2) when it has them
  7. **Backup & restore**, including restoring `config.yaml` by hand, and that logs are not in backups; the
     automatic snapshots (BAK-13 to BAK-17): where they are, their settings, their disk cost (archive size × number
     kept), that they need to be copied off the host to survive a lost disk, and that a full disk stops an upgrade
  8. **Logs**: what the server log and the audit log contain, retention settings, export, and the privacy note
     of LOG-23
  9. **Content safety** (what is accepted and how it is rendered; in apps with uploads, who may read an upload
     (SEC-9), the 24-hour expiry of unused uploads, what deleting an image does to each content type, and that
     deleted images stay in older backups (UPL-3, UPL-4, UPL-7))
  10. **Development** (commands table, project layout table, link to `AGENTS.md` and this spec)
  11. **Troubleshooting** (refuses to start, setup password missing, locked out, rate limits, proxy/HTTPS,
      "maintenance in progress", a pre-migration snapshot that failed (BAK-15), a restore refused with
      `insufficient_space` (free space, or `backup.auto.minFreeBytes: 0`, BAK-4 step 3), recovering from an
      interrupted or failed restore by hand with the pre-restore backup, then deleting the `restore-failed.json`
      marker (BAK-11), going back to the version before the core (ADO-3), and deleting `*.restore-old-*` paths a
      restore could not remove (BAK-4); pointing to the Server log tab first)
  12. **Credits** (every bundled font with its authors, licence and source, UI-15)

### 20.2 AGENTS.md (for agents)

- **DOC-2** **AGENTS.md.** `AGENTS.md` MUST be the agent entry point, and `CLAUDE.md` MUST contain only `@AGENTS.md`.
  It MUST have these parts, in this order, and SHOULD use exactly these headings:

  | Part | Content |
  | --- | --- |
  | `# Agent guide — <App Name>` | At most two paragraphs: what the app is, how it is deployed |
  | `## Spec` | The core version the app uses and its libraries (PKG-1). The pinned copy `docs/agt-webapp-spec.md` with the version and tag it follows (SPEC-2), and links to `docs/agt-webapp-rules.json`, `docs/agt-app-profile.json` and `docs/agt-deviations.json`, saying to use them to find the rules that apply and the ones the app does not meet (SPEC-5, SPEC-6, DOC-3) |
  | `## Branches` | The default branch, any development branch that release candidates are tagged on (VER-11), and any branch that MUST NOT be pushed to and why |
  | `## Commands` | The `package.json` scripts (TEST-1) and how to run a single test file |
  | `## Where things live` | The top-level folders and the few entry files an agent starts from, one line each, then a link to `docs/FILES.md` if the app has one |
  | `## Conventions and gotchas` | The app's own rules that the spec does not already state, one bullet each, naming the file or symbol they concern |
  | `## Deviations from the AGT web app spec` | One line linking `docs/agt-deviations.json` (DOC-3), never a list of its own |

  - **Size budget.** `AGENTS.md` SHOULD be at most 12,288 bytes (12 KB), so an agent can always read it whole. It MUST
    NOT repeat the spec: a convention that only restates a rule names the rule ID instead.
  - **File map.** An app SHOULD have `docs/FILES.md`, which maps every source folder and every file an agent may need
    to change to its purpose (path → purpose table) and MAY be as long as it needs. Agents read it when they look for
    a file, not on every task.
  - **Kept current.** Both files MUST be updated in the same PR as the code they describe.
- **DOC-3** **Deviations file.** Every app MUST keep `docs/agt-deviations.json`, the only list of the rules it does
  not meet, or meets differently, in the spec version it pins: every MUST it breaks and every SHOULD it does not
  follow. It MUST be a JSON object with exactly the keys `specVersion` (the version of its pinned copy, SPEC-2) and
  `deviations`, an array (`[]` if there are none) of objects with these keys:

  | Key | Value |
  | --- | --- |
  | `rules` | A non-empty array of the rules it breaks: rule IDs of either document listed in `docs/agt-webapp-rules.json`, only those the app does not meet, never every rule of a section. For binding text without an ID (a principle, a section's introduction), its section as `"§N"` or `"§N.M"`, listed in the index's `sections` |
  | `status` | `permanent` (kept on purpose, agreed with the maintainer) or `to-fix` |
  | `fixIn` | With `to-fix` only, and then required: the one app version (§21) whose release removes it, e.g. `"4.0.0"`. A deviation removed over several releases is one entry per release, each with its own `differs` |
  | `issue` | Optional: the app repository's issue that agreed or tracks it, e.g. `"#66"` |
  | `differs` | What the app does instead, in plain text |
  | `reason` | Why |
  | `limits` | Optional: the limits the app keeps to and the tests that check them |

  - **Kept current.** The PR that adds, narrows or removes a deviation MUST update the file in the same PR, and the PR
    that removes the last part of one MUST delete its entry. A deviation that is not in the file is a bug (§0).
  - **Checked.** The app's tests (TEST-1) MUST check the file: the exact keys and types above, `fixIn` exactly when
    the status is `to-fix`, `specVersion` equal to the profile's (SPEC-6), and every rule ID and section present in
    `docs/agt-webapp-rules.json`.
  - **Read.** Before changing code a rule covers, an agent MUST look up in the file the rule's ID, its section (as
    `docs/agt-webapp-rules.json` gives it) and every section that contains it, and read each matching entry whole,
    `limits` included. For UI-5, in §15.2:

    ```bash
    jq '.deviations[] | select(.rules | any(IN("UI-5", "§15.2", "§15")))' docs/agt-deviations.json
    ```

  For example:

  ```json
  {
    "specVersion": "9.0.0",
    "deviations": [
      {
        "rules": ["API-2", "API-8"],
        "status": "to-fix",
        "fixIn": "4.0.0",
        "issue": "#66",
        "differs": "The deprecated 2.x member routes /api/admin/users still answer beside /api/admin/members.",
        "reason": "VER-10 removes them only in the next major, after a minor release listed them as deprecated."
      }
    ]
  }
  ```

## 21. Versioning and releases

Every AGT app is versioned with [Semantic Versioning 2.0.0](https://semver.org/): `MAJOR.MINOR.PATCH`. The version
tells operators what an upgrade means for them. A major upgrade may need action, while a minor or patch upgrade
never does.

### 21.1 The version number

- **VER-1** The app version MUST be the `version` field in `package.json`, and nowhere else. `package-lock.json` MUST
  follow it: set both with `npm version <version> --no-git-tag-version`. The version MUST be a full SemVer version
  without build metadata: `MAJOR.MINOR.PATCH`, optionally followed by a release-candidate suffix (VER-7).
- **VER-2** The app MUST report its version, always read from `package.json` at startup (SRV-3):
  - OpenAPI `info.version` (API-12);
  - `appVersion` in every backup manifest (BAK-2);
  - the startup server log entry (LOG-8);
  - the admin dashboard header, from `version` in `GET /api/admin/session`.

  The public UI MAY show it.

### 21.2 What each part means

Classify a change by its effect on the people who run and use the app: operators (install, config, upgrade),
API clients, and users. When a change fits more than one level, the highest level wins. When in doubt, choose the
higher level.

- **VER-3** **MAJOR**: the upgrade can break an existing installation or client, or needs operator action. A change
  MUST bump MAJOR if it is any of:
  - **API break** (API-12): a removed or renamed route, parameter or response field; a changed type or meaning; a
    newly required request field; stricter validation that rejects input the previous version accepted; a changed
    status code or response shape.
  - **Operator break**: a removed or renamed `config.yaml` key, environment variable, Compose service or volume, or
    default port; a changed default that changes how existing installations behave; a change that stops backups made
    by the previous version from being restored.
  - **Irreversible data change**: a migration that deletes or rewrites existing data (dropping a table or column
    that holds data, transforming stored values). Migrations that only add schema are not major (VER-4).
  - **Raised runtime requirement**: a newer Node.js major, Ubuntu/Debian release or Docker Compose feature than the
    previous version needed.
  - **Database engine change** (DATA-2).
- **VER-4** **MINOR**: new capability that existing installations and clients can ignore. A change MUST bump at least
  MINOR if it is any of:
  - new features, routes, optional request fields, query parameters and response fields;
  - new config keys or settings whose defaults keep the current behaviour;
  - additive migrations (new tables, columns, indexes, backfills that don't lose data);
  - new locales or UI text;
  - deprecations (VER-10);
  - visible UI changes, including removing a UI-only feature that has no API or configuration impact (list it
    under **Removed**).
- **VER-5** **PATCH**: any other change that ships MUST bump at least PATCH. These are corrections that keep
  documented behaviour: bug fixes, security fixes, translation fixes,
  performance improvements, refactors, and dependency updates that don't raise runtime requirements or change
  behaviour.
- **VER-6** **No bump**: changes to files that don't ship (documentation outside the UI, tests, CI, `AGENTS.md`,
  this spec) MAY leave the version as it is. Anything that changes what is built or deployed (code, assets,
  migrations, `Dockerfile`, `docker-compose.yml`, `deploy/`, `config.example.yaml`) MUST bump at least the patch.

### 21.3 Pre-1.0 and release candidates

- **VER-7** New apps MUST start at `0.1.0`. While the major version is 0, a change that VER-3 calls major MUST bump
  the MINOR version, and everything else PATCH. The app MUST release `1.0.0` when it is first deployed to a live
  instance; from then on VER-3..6 apply in full.

  Release candidates `X.Y.Z-rc.N` (N from 1) MAY be tagged to test a release before it ships, on `main` or on a
  development branch that `AGENTS.md` names. Set the version to `X.Y.Z-rc.N` in a PR, tag it, then set it back to
  `X.Y.Z` for the release. Release candidates MUST NOT run on a live instance.

### 21.4 Bumping in each PR

- **VER-8** Each PR that VER-6 does not exempt MUST bump the version in the same PR, relative to the **last released
  version** (the newest `vX.Y.Z` tag, VER-11), to the level its changes need. `main` therefore always carries the
  version that would ship next. If `main` already carries an unreleased bump at that level or higher, the PR MUST keep
  it. Example: after release `2.1.0`, a fix makes `main` `2.1.1`. A new feature then makes it `2.2.0`, and a second
  feature keeps `2.2.0`. A breaking change then makes it `3.0.0`.

  The PR description MUST state the level and the rule that requires it (e.g. "Minor: new optional query parameter,
  VER-4").

### 21.5 CHANGELOG

- **VER-9** Every app MUST have a `CHANGELOG.md` at the repository root in [Keep a Changelog
  1.1.0](https://keepachangelog.com/en/1.1.0/) format. The PR that changes the app MUST also add its entries.
  - Headings MUST be `## [X.Y.Z] - Unreleased` while unreleased (it always matches `package.json`), then
    `## [X.Y.Z] - YYYY-MM-DD` when released. Newest first.
  - Groups MUST come in this order and only when non-empty: **Upgrade notes** (major versions only, and always present
    for them), **Added**, **Changed**, **Deprecated**, **Removed**, **Fixed**, **Security**.
  - Entries MUST be short sentences for operators and users, not commit messages, and link the PR.
  - **Upgrade notes** MUST say exactly what an operator has to do before or after upgrading: back up first; renamed
    keys or variables, old and new; new runtime requirements; one-time steps. Every breaking change in the version
    MUST have a note.
  - The in-app change log, if an app has one, is separate user-facing content; it MUST NOT replace `CHANGELOG.md`.

### 21.6 Deprecation

- **VER-10** Before a major version removes or renames a `config.yaml` key, environment variable, or API route,
  parameter or field, that item MUST be deprecated in at least one earlier minor release:
  - it MUST keep working unchanged;
  - `CHANGELOG.md` MUST list it under **Deprecated**, with its replacement and the major version that removes it;
  - API routes and schema properties MUST be marked `deprecated: true`, so they show as deprecated in
    `/api/openapi.json`;
  - a renamed config key or environment variable MUST be accepted under both names. If both are set, the new one
    MUST win, and the server log MUST warn once at startup (LOG-8) whenever the old name is used.

  A security fix MAY skip the deprecation period when keeping the old behaviour would leave users exposed. The
  upgrade notes MUST say so.

### 21.7 Tags and releases

- **VER-11** A release MUST be an annotated git tag `vX.Y.Z` (the `package.json` version with a `v` prefix) on a
  commit on `main` where `CHANGELOG.md` has the dated heading for that version, plus a GitHub Release named `vX.Y.Z`
  whose body is that version's CHANGELOG section. Only a release candidate MAY be tagged on a development branch
  (VER-7). Release candidates MUST be marked as pre-releases. Tags MUST NOT be moved or deleted: a bad release is
  fixed by a new patch release.
- **VER-12** Agents prepare releases but MUST NOT publish them on their own. The **release PR** MUST only change the
  version's CHANGELOG heading from `Unreleased` to the release date; its description SHOULD carry the dependency
  review (STACK-6) and MUST carry the results of the acceptance tests (TEST-6 to TEST-9): a passing CI run of `npm run
  test:e2e` on the release commit, the ticked TEST-7 list, and what TEST-8 and TEST-9 checked. A release MUST NOT be
  tagged while any of them fails; fix it in a new PR first. Agents MUST create the tag and the GitHub Release only
  when the maintainer explicitly asks for that release.
- **VER-13** Installations run released versions. The README's install and upgrade steps MUST check out a release tag,
  not `main` (DEP-5), and tell operators to read the CHANGELOG upgrade notes and take a backup before upgrading.
  Downgrading in place is not supported, because an app refuses a newer schema (DATA-4). The README MUST document
  rolling back as: check out the previous tag, then restore the backup taken before the upgrade.

## 22. Agent workflow

- **WF-1** Branches: each app MUST document its branches in `AGENTS.md`. Branches that serve live instances
  (e.g. `staging`, `prod`) MUST NOT be pushed to directly; changes arrive by reviewed PR.
- **WF-2** Commit messages SHOULD be one short imperative sentence ("Add event action toast notifications"), with
  a body when the change needs explaining. They MUST cite requirement IDs when a change implements or deviates from
  this spec.
- **WF-3** Each PR MUST have one concern. Code, tests, translations, README/AGENTS.md and `config.example.yaml` MUST
  change together.
- **WF-4** Agents MUST NOT weaken a security rule (§10, §11, APP-9 to APP-15, AUTH-*) to make something work. If a
  rule blocks a real need, they MUST stop and propose a spec change (a PR to the spec repository, SPEC-4).
- **WF-5** Before an agent finishes, all of these MUST hold: `npm run check` passes; new strings are translated into
  all locales; new routes have full schemas and appear in `/api/openapi.json`; new config keys are in the schema,
  `config.example.yaml` and the README tables; new tables have a migration; the version is bumped as §21 requires and
  `CHANGELOG.md` has the entries (VER-8, VER-9); the compliance checklist below still holds.

## 23. Compliance checklist

Use this list to review a new app or a large change. Every item must be true or listed in the app's deviations file
(DOC-3).

- [ ] Slug registered; names follow NAME-2; unique default port.
- [ ] Stack and layout match §3–§4; lockfile committed; `npm run check` passes.
- [ ] The core and its libraries from one release, unedited, with nothing of them copied (PKG-1, PKG-2); the template
  file check, the `security.json` check and the core's tests for apps pass (PKG-5 to PKG-7).
- [ ] `npm run test:e2e` passes in CI; every release PR records the TEST-6 to TEST-9 results (§19.1, VER-12).
- [ ] SQLite, one process per data directory (DATA-2); migrations only for the app's own tables (MIG-2); UUIDv4 IDs;
  UTC times.
- [ ] Every `/api/` route has full TypeBox schemas, `operationId`, tags, security; `/api/openapi.json` is
      complete (API-13 test); error bodies follow API-6.
- [ ] `config.yaml` validated, read-only, documented; `.env` holds only secrets; env vars limited to CFG-2.
- [ ] Settings tab with config-file-wins precedence enforced on the server (CFG-6..9).
- [ ] Single admin; first-run setup with `AGT_<APP>_SETUP_PASSWORD`; operator told to remove it (AUTH-6).
- [ ] Members (if any): their own cookie and session table, never accepted on admin routes; roles enforced on the
      server; local usernames and passwords per MEM-3; Members tab; sessions ended on every loss of access; never
      in backups; Remember me (if offered) per MEM-11, with **Sign out on all devices** (§9.4).
- [ ] AGT sign-in (if any): off by default; one `IamClient`; the IAM-3 request and IAM-5 mapping; password, token
      and API key never stored or logged; `iam.localSignIn` (IAM-13); tested against a fake AGT IAM (§9.5).
- [ ] Discord webhooks (if any): off by default; URLs only in `.env`, checked at startup; one `DiscordClient`;
      public fields only and no mentions; outbox outside the data write with bounded retries; tested against a fake
      Discord (§10.9).
- [ ] Fetched list (if any): `https://` source in `config.yaml`; fetched only when the Admin asks or schedules it;
      limits; validated; failed fetches change nothing; new entries unselected (§11.2).
- [ ] Embed (if any): read-only public page; framable only by `embed.allowedOrigins`; every other response keeps
      SEC-1 and SEC-2 (§11.3).
- [ ] Sessions, CSRF header, no CORS, rate limits, CSP and headers (SEC-1..7).
- [ ] Uploads (if any): readable and referenced only as SEC-9 says; uses recorded; unused uploads expire after 24
      hours; Images tab; members manage their own while `uploads.membersManage` is on (§7.4).
- [ ] Uploads checked by magic bytes, no SVG; ZIPs read safely; Markdown rendered safely; no outbound requests
      except the optional features of SEC-14.
- [ ] Alerts listed in the dashboard; delivery (if any) off by default; no private data in them (§25).
- [ ] ALTCHA + rate limit + moderation on every anonymous write (§11.1), or no anonymous writes.
- [ ] Automatic snapshots: scheduled, pre-migration and pre-restore, kept per kind, listed in the dashboard with
      download, restore and delete; a failed pre-migration snapshot stops startup (§12.4).
- [ ] Backup & restore with the BAK-2 manifest, preview re-run on restore, operation lock with draining and `503
  maintenance`, consistent snapshot, pre-restore backup, atomic swap with a restore marker, health check and rollback,
  never writes `config.yaml` (§12).
- [ ] Server log and audit log in a separate log store, shown in the admin dashboard with filters, export and the
      error badge; audit via one hook, coalesced, IP-pseudonymized, append-only; retention settings; not in
      backups (§13).
- [ ] Two Vite entries (three with an embed); `apiRequest()`; no client caching of server data.
- [ ] Design tokens verbatim; AGT fonts and logo bundled, with their licence files and a README Credits section
  (UI-15); portal codes shown in NMS Glyphs Mono with hex text (UI-14); the shared component classes (UI-9, UI-19);
  responsive to 300 px.
- [ ] The UI-18 footer on every public page: the ten standard links in order, the app's own links after them,
      the copyright line; collapsed on every page view, `inert` while collapsed, Escape closes it; none in the admin
      dashboard or the embed.
- [ ] WCAG 2.2 AA in both themes: dialogs via `useDialog`, labelled icon buttons, live regions, font scale.
- [ ] Automatic, Dark and Light themes in the Settings dialog, stored as `theme`, applied by the unmodified
      `/theme.js` before the first paint; no colour outside the tokens, `color-mix()` and `light-dark()` (UI-2).
- [ ] All 10 locales complete for public and admin strings; no hard-coded UI text.
- [ ] Preferences export and import in the Settings dialog, in the PRF-2 file format, applied in the browser (§17.1).
- [ ] Docker Compose install documented and working; healthcheck; non-root; hardened.
- [ ] README sections per DOC-1; AGENTS.md with DOC-2's parts; every deviation in `docs/agt-deviations.json`, checked
  by a test (DOC-3).
- [ ] `docs/agt-webapp-spec.md` and `docs/agt-webapp-rules.json` are unmodified copies from a tagged spec release,
      and `AGENTS.md` names its version and tag (SPEC-2, SPEC-5); `docs/agt-app-profile.json` names that version and
      every optional feature the app has (SPEC-6).
- [ ] SemVer version in `package.json`, bumped in each PR (§21); `CHANGELOG.md` with upgrade notes for majors;
      deprecations before removals; releases tagged `vX.Y.Z` with GitHub Releases; installs check out tags.
