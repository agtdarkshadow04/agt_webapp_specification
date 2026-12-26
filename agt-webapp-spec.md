# AGT Web Application Specification

| | |
| --- | --- |
| **Spec version** | 9.0.0 |
| **Status** | Normative. 6.0.0 is the first production-ready version; earlier versions were development releases, and apps that follow one should move to 6.0.0 (SPEC-3) |
| **Audience** | AI coding agents that design, build, review or maintain AGT web applications |
| **Source** | [`agtdarkshadow04/agt_webapp_specification`](https://github.com/agtdarkshadow04/agt_webapp_specification), released as tags `vX.Y.Z` (SPEC-1) |
| **Reference implementation** | [`agtdarkshadow04/agt_event_calendar`](https://github.com/agtdarkshadow04/agt_event_calendar) (AGT Event Calendar); its deviations are listed in its `docs/agt-deviations.json` (DOC-3), or, at a Reference version that predates DOC-3, in the deviations table of its `AGENTS.md` |
| **Reference version** | AGT Event Calendar [3.1.0](https://github.com/agtdarkshadow04/agt_event_calendar/releases/tag/v3.1.0) (tag `v3.1.0`), which follows spec 7.0.0, member accounts (§9.4) and AGT sign-in (§9.5) included. Rules added since 7.0.0 have no reference implementation yet |
| **Assets** | [`assets/`](https://github.com/agtdarkshadow04/agt_webapp_specification/blob/v9.0.0/assets/README.md) in the source repository: the AGT logo and fonts, with SHA-256, sources and licences (UI-15) |
| **Owner** | Alliance of Galactic Travellers; maintained by [`agtdarkshadow04`](https://github.com/agtdarkshadow04) |
| **Release date and approval** | The date of this version's section in `CHANGELOG.md`. A version is approved when the owner merges its release PR and creates the annotated tag `vX.Y.Z` (SPEC-1); the tag's GitHub Release is the record |
| **Security contact** | Report vulnerabilities in the spec or in an AGT app privately through the repository's **Security** tab → **Report a vulnerability** (GitHub private vulnerability reporting), never in a public issue |

This document defines how every Alliance of Galactic Travellers (AGT) web application is built: stack,
repository layout, API, data storage, configuration, authentication, security, backups, UI design,
internationalization, deployment, testing and documentation. Follow it whenever you create a new AGT app or
change an existing one.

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

- **Precedence.** This spec is the baseline. An app's `AGENTS.md` MAY tighten a rule but MUST NOT loosen one unless the
  app's `docs/agt-deviations.json` lists the rule, giving the rule ID and the reason (DOC-3). A deviation that is not
  documented is a bug.
- **When the spec is silent,** do what the reference implementation does at the **Reference version** in the header (not
  its latest commit, which may already follow a newer spec), except where its deviations file (DOC-3), or at a Reference
  version that predates DOC-3 the deviations table of its `AGENTS.md`, lists a deviation for that topic: then follow the
  spec, not the reference. The calendar's app-specific features (Migrate from Amplify, legacy 4-hex event IDs,
  bookmarks, national holidays and the change-log content type, the anthem audio, the portal glyph tool link) are
  examples, not templates.

### 0.1 Where the spec lives

- **SPEC-1** The source of truth is the `agt-webapp-spec.md` file in the
  [`agtdarkshadow04/agt_webapp_specification`](https://github.com/agtdarkshadow04/agt_webapp_specification)
  repository. Each spec release is an annotated tag `vX.Y.Z` on its `main` branch, with an entry in that repository's
  `CHANGELOG.md`. Released tags MUST NOT be moved or deleted. While a version is still `Unreleased`, the maintainer
  MAY tag release candidates `vX.Y.Z-rc.N` (N from 1) on `main`, so the reference implementation can build against
  the version before it is released. A release candidate MUST NOT be used on a live instance.
- **SPEC-2** Every app MUST keep a **pinned copy** of the spec version it follows at `docs/agt-webapp-spec.md`,
  byte-identical to `agt-webapp-spec.md` at that release tag. An app MAY pin a release candidate (SPEC-1) only while it
  builds towards that version, and MUST pin the released tag before its own next release. The app's `AGENTS.md` MUST
  name the version and the tag (DOC-2). The copy MUST NOT be edited: the app's differences go in its deviations file
  (DOC-3), and changes to the rules go to the spec repository as a PR. Agents read the pinned copy, not the spec
  repository's `main`, so they follow the rules the app has actually adopted.
- **SPEC-3** Moving an app to a newer spec version MUST be a PR of its own in the app's repository. It MUST replace the
  copy and `docs/agt-webapp-rules.json` with the files from the new tag, update the version and tag in `AGENTS.md`, and
  update `docs/agt-app-profile.json` (SPEC-6): `specVersion`, and `features` checked against the new version's §0.2
  table, which can add a tag for a feature the app already has. It MUST then either implement the new rules or list each
  unimplemented one in `docs/agt-deviations.json` with the status `to-fix` (DOC-3), and update that file's
  `specVersion`, checking every listed rule ID against the new rule index, and every listed section by its title,
  updating the number of a section that moved. An app MAY lag behind the newest spec within SPEC-7's window, but its
  `AGENTS.md` MUST always state which version it follows.
- **SPEC-4** **Changing this spec.** A change MUST be a PR in the spec repository that changes only the spec and the
  files that go with it: `rules.json` (SPEC-5), `README.md`, `CHANGELOG.md`, `AGENTS.md`, `assets/`, `scripts/` and
  `.github/`. The PR MUST bump the spec version (separate from the apps' versions, which follow
  [§21](#21-versioning-and-releases)): major for a new or stricter MUST, minor for a new SHOULD/MAY or a new section,
  patch for clarifications. A MUST inside an optional feature (one an app MAY offer, such as MEM-11) binds only apps
  that offer it: adding the feature with its MUSTs is minor, while a new or stricter MUST in a feature that apps already
  offer is major. The PR MUST add a `CHANGELOG.md` entry, with upgrade notes for a major version (SPEC-8), and keep
  requirement IDs stable: it MUST NOT reuse or renumber an ID, and a removed rule MUST keep its ID, followed by
  `*Removed in X.Y.Z: <reason>.*` in place of its text, instead of being deleted. New design tokens, locales and
  registry entries MUST be added here first, then in apps. As with apps (VER-12), agents MUST create release tags only
  when the maintainer asks.
- **SPEC-7** **Upgrade window.** Within 90 days of each major release (its tag `vX.0.0`, not a release candidate), every
  app MUST open its upgrade PR (SPEC-3) to that version or a later one. When a major release puts an app more than one
  major behind the newest released version, the app MUST merge an upgrade that brings it within one major within 90 days
  of that release, and MUST NOT follow a version more than one major behind after that day. A later major release does
  not move that deadline: an app that is already overdue stays overdue. Minor and patch releases have no deadline: an
  app MAY take them with its next upgrade. The upgrade PR MAY list new rules as `to-fix` deviations (SPEC-3, DOC-3); the
  window is about following the new version, not about meeting every rule at once.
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
    per-app bullet, MUST be a checkbox. Steps MUST NOT come before the first group, and a group's general steps MUST NOT come after its
    `Per app:`. Numbered lists MUST NOT be used.

  `scripts/check_spec.py` MUST check this shape for every major version from 9.0.0 on.

### 0.2 Optional features and the rule index

Some rules apply only to apps that have an optional feature or use one database engine. Each such feature has a tag:

| Tag | An app has it if it … | Rules |
| --- | --- | --- |
| `sqlite` | stores its data in SQLite (DATA-2) | DATA-5 |
| `postgres` | stores its data in PostgreSQL (DATA-2) | DATA-11, BAK-6, BAK-12, DEP-3 |
| `uploads` | stores uploaded files (DATA-9) | [§7.4](#74-uploaded-files) |
| `members` | has member accounts | [§9.4](#94-member-accounts) |
| `iam` | offers AGT sign-in | [§9.5](#95-agt-sign-in) |
| `discord` | posts to Discord webhooks | [§10.9](#109-discord-webhooks) |
| `fetch` | fetches a public list | [§10.10](#1010-fetching-a-public-list) |
| `embed` | has an embed page | [§10.11](#1011-embeds) |
| `anonymous-writes` | accepts writes from anonymous visitors | [§11](#11-anonymous-input-and-altcha) |

Every other rule applies to every app, though it can still have clauses for one feature (e.g. "Postgres apps …").

- **SPEC-5** **Rule index.** The spec repository's `rules.json`, generated from this file by `scripts/check_spec.py`,
  MUST list every rule: its `id`, `section` and `sectionTitle`, `level` (the strongest keyword it uses: `MUST`, `SHOULD`
  or `MAY`), `appliesTo` (the tags above, or `["all"]`), the `lines` it spans in this file and a one-line `summary`. It
  MUST also list every section: its `section`, `title`, `appliesTo`, the line of its `heading` and the lines of its
  `intro` (the text before its first rule or subsection, or `null`), because an introduction can bind too. Its
  `specVersion` is the version of this file. Every app MUST keep the file from the tag it pins (SPEC-2) at
  `docs/agt-webapp-rules.json`, byte-identical, so agents can find the rules that apply to it (SPEC-6) and read only
  those lines of the pinned copy. An agent that reads only some lines MUST also read §0 and the `intro` of every section
  whose rules it reads and of the section that contains it (§18 for §18.1). The index MUST NOT be read as the rules: the
  text of this file is normative.
- **SPEC-6** **App profile.** Every app MUST keep `docs/agt-app-profile.json`, a JSON object with exactly these keys:
  `app`, its slug (NAME-1); `specVersion`, the version of its pinned copy (SPEC-2); and `features`, the tags of §0.2
  that the app has, sorted, with exactly one of `sqlite` and `postgres` (DATA-2). The list MUST name every feature the
  app has and no other. A rule or section intro applies to the app when its `appliesTo` in
  `docs/agt-webapp-rules.json` is `["all"]` or names a tag in `features`. The PR that adds or removes a feature MUST
  update `features`, and the PR that moves the app to a new spec version (SPEC-3) MUST update `specVersion` and check
  `features` against the new version's §0.2 table. For
  example:

  ```json
  {
    "app": "event-calendar",
    "specVersion": "9.0.0",
    "features": ["anonymous-writes", "iam", "members", "sqlite", "uploads"]
  }
  ```

  An agent can list the rules that apply with `jq`:

  ```bash
  jq --slurpfile p docs/agt-app-profile.json '.rules[] | select(.appliesTo | any(. == "all" or
    IN($p[0].features[]))) | "\(.id) \(.lines[0])-\(.lines[1]) \(.summary)"' -r docs/agt-webapp-rules.json
  ```

## 1. Principles

1. **Self-hosted and self-contained.** An AGT app runs entirely on the operator's machine. No cloud services,
   no third-party CDNs, no telemetry, no outbound requests from the server. The exceptions are optional features,
   each off by default and limited to what its section allows: AGT sign-in ([§9.5](#95-agt-sign-in)), Discord
   webhooks ([§10.9](#109-discord-webhooks)) and fetching a public list ([§10.10](#1010-fetching-a-public-list)).
2. **One operator, one admin.** Each instance has exactly one admin account, created on first run. An app MAY
   also have member accounts ([§9.4](#94-member-accounts)), which never administer the instance.
3. **Secure by default.** Safe defaults that need no tuning; dangerous options do not exist.
4. **Config file wins.** What the operator writes in `config.yaml` cannot be overridden from the UI, the API,
   a restore or a migration.
5. **Boring, uniform technology.** Every app uses the same stack and layout, so an agent that knows one AGT
   app knows them all.
6. **Recoverable.** Every instance can be backed up and restored from its admin dashboard.
7. **Accountable.** The admin can see what the server did (server log) and what users did (audit log).
8. **For a global community.** Every UI is accessible and available in all AGT locales.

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
  | Docker Compose service / named volume | `<app>` / `<app>-data` (and `<app>-db` for Postgres) |
  | Docker image | `agt-<app>:latest` |
  | Postgres database and role | `agt_<app_snake>`; restore preview database `agt_<app_snake>_preview` (BAK-3) |
  | Local install: system user, code, config, data | `agt-<app>`, `/opt/agt-<app>`, `/etc/agt-<app>/`, `/var/lib/agt-<app>/` |
  | systemd unit | `agt-<app>.service` |
  | Backup file / manifest `format` | `agt-<app>-backup-<timestamp>.zip` / `agt-<app>-backup` |

- **NAME-3** Every app MUST use the same CSRF header: `x-agt-request: 1` (see [SEC-5](#103-csrf-and-cors)).

### 2.1 App registry

Each app has a unique default port, so several AGT apps can run on one host without changing configuration.
Add a row (next free port) when you create an app.

| Slug | Display name | Repository | Default port | Database |
| --- | --- | --- | --- | --- |
| `event-calendar` | AGT Event Calendar | `agtdarkshadow04/agt_event_calendar` | 8080 | SQLite |
| `knowledge-base` | AGT Knowledge Base | `agtdarkshadow04/agt_knowledge_base` | 8081 | PostgreSQL |
| `trivia` | AGT Galactic Trivia | `agtdarkshadow04/agt_trivia` | 8082 | SQLite |
| `htf-operations-log` | HTF Operations Log | `agtdarkshadow04/agt_htf_operations_log` | 8083 | SQLite |
| `dispatch` | AGT Dispatch | `agtdarkshadow04/agt_dispatch` | 8084 | SQLite |
| `screenshot-scanner` | AGT Screenshot Scanner | `agtdarkshadow04/agt_screenshot_scanner` | 8085 | SQLite |

## 3. Technology stack

- **STACK-1** Apps MUST use this stack. Adding a runtime dependency that is not listed here requires a reason
  in the PR description.

| Concern | Choice |
| --- | --- |
| Runtime | Node.js 26 LTS and npm 11.20 or newer within npm 11 (STACK-7), pinned with `"engines": { "node": ">=26.0.0 <27", "npm": ">=11.20.0 <12" }`; ESM only (`"type": "module"`) |
| Language | TypeScript (`~7.1`), `strict`, `noUnusedLocals`, `noUnusedParameters`, `noFallthroughCasesInSwitch` |
| Server | Fastify 5 with `@fastify/type-provider-typebox` and `@sinclair/typebox` |
| Server plugins | `@fastify/cookie`, `@fastify/rate-limit`, `@fastify/static`, `@fastify/multipart` (if uploads), `@fastify/swagger` |
| API description | OpenAPI 3.1, generated from route schemas ([§6](#6-rest-api-and-openapi)) |
| Database | SQLite via `better-sqlite3`, **or** PostgreSQL via `pg` ([§7](#7-data-storage)) |
| Config parsing | `yaml` + TypeBox schema |
| Client | React 19 + Vite 8 (`vite` `^8.3`, `@vitejs/plugin-react` `^6.3`) |
| Markdown (if needed) | `react-markdown` + `remark-gfm` only ([SEC-12](#106-user-content)) |
| Captcha (if anonymous writes) | `altcha` (widget) + `altcha-lib` (server) ([§11](#11-anonymous-input-and-altcha)) |
| ZIP (backups) | `yazl` (write) + `yauzl` (read) |
| Logging | `pino` (Fastify's logger) to stdout and the log store ([§13](#13-logging)) |
| Server bundle | `esbuild` (`^0.28`; Vite 8 needs 0.27 or newer) → `dist-server/index.mjs` |
| Tests | `node:test` + `node:assert/strict`; Fastify `inject()` for HTTP |
| Browser tests (dev only, TEST-6) | `@playwright/test` with Chromium; optionally `@axe-core/playwright` |
| Lint | `tsc -b` (no ESLint, no Prettier) |

The `engines` ranges MUST be exactly the release lines above, with an upper bound: a range without one (such as
`>=26.0.0`) also accepts Node.js 27 and every later major, none of which this spec version has reviewed. Moving
to the next LTS line is a major spec change (STACK-5). npm only warns about an `engines` mismatch unless
`engine-strict` is set; apps MAY add `engine-strict=true` to a committed `.npmrc` to make it an error. Apps do not
set `packageManager`, which only Corepack reads.

- **STACK-2** The client MUST NOT use a router library or a global state library (Redux, Zustand, …).
  Use React state, context and URL query parameters. An app with more than one public page MAY add a second
  Vite entry instead of a router.
- **STACK-3** Apps MUST NOT add a CSS framework (Tailwind, Bootstrap, …) or a component library. They MUST use plain
  CSS with the AGT design tokens ([§15](#15-visual-design-system)).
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
  Dockerfile and DEP-6 install the build tools `better-sqlite3`'s `node-gyp rebuild` needs). Approve any other script
  only with a reason in the PR description.

## 4. Repository layout

- **REPO-1** Apps MUST use this layout. Files marked *(if …)* exist only when the feature does.

```text
agt_<app_snake>/
├── AGENTS.md                 # agent guide (§20.2); CLAUDE.md contains only "@AGENTS.md"
├── CLAUDE.md
├── README.md                 # operator documentation (§20.1)
├── LICENSE
├── CHANGELOG.md              # release notes (§21.5)
├── docs/
│   ├── agt-webapp-spec.md    # pinned copy of the spec version the app follows (SPEC-2); never edited
│   ├── agt-webapp-rules.json # its rule index, from the same tag (SPEC-5); never edited
│   ├── agt-app-profile.json  # the app's slug, spec version and optional features (SPEC-6)
│   ├── agt-deviations.json   # the rules the app does not meet (DOC-3)
│   └── FILES.md              # the file map: every source folder and file with its purpose (DOC-2)
├── Dockerfile
├── docker-compose.yml
├── .env.example              # secrets/bootstrap only, documented
├── config.example.yaml       # every key, commented, with its default
├── .gitignore  .dockerignore .gitattributes
├── deploy/
│   ├── agt-<app>.service     # systemd unit for local installs (§18.2)
│   ├── Caddyfile.example     # TLS reverse proxy example
│   └── postgres-init/10-app-role.sh  # Postgres apps: creates the non-superuser role and databases (DEP-3)
├── index.html                # public SPA entry
├── admin.html                # admin dashboard entry (noindex)
├── embed.html                # (if an embed) the embed page entry (EMB-1)
├── package.json  package-lock.json
├── tsconfig.json tsconfig.app.json tsconfig.node.json tsconfig.server.json
├── vite.config.ts
├── playwright.config.ts      # browser tests (TEST-6)
├── tests/e2e/                # *.spec.ts (TEST-6)
├── public/                   # bundled static assets: logo, fonts (never hotlinked)
├── server/
│   ├── index.ts              # entry: load config, open DB, read env, listen, graceful shutdown
│   ├── app.ts                # buildApp(context, options): plugins, headers, errors, public routes, static
│   ├── authentication.ts     # the one onRequest hook: Admin and member sessions, CSRF (AUTH-9, MEM-5)
│   ├── routes.ts             # apiRoutes: the core routes and every area's table (SRV-12)
│   ├── adminRoutes.ts        # the /api/admin/* table (SRV-12)
│   ├── memberRoutes.ts       # (if members) the /api/member/* and /api/admin/members table (§9.4)
│   ├── iam.ts                # (if AGT sign-in) IamClient (§9.5)
│   ├── discord.ts            # (if Discord webhooks) DiscordClient and the outbox sender (§10.9)
│   ├── listFetch.ts          # (if a fetched list) ListFetcher (§10.10)
│   ├── openapi.ts            # @fastify/swagger registration and shared schemas
│   ├── config.ts             # TypeBox config schema, defaults, EDITABLE_SETTINGS
│   ├── context.ts            # AppContext (SRV-3), settings precedence helpers
│   ├── db.ts                 # open DB, MIGRATIONS list, runMigrations
│   ├── migrations/0001_initial.sql
│   ├── migrations/logs/0001_initial.sql   # log store migrations (LOG-1)
│   ├── migrations/control/0001_operation.sql # Postgres: control schema (BAK-12)
│   ├── repository/           # all SQL, one module per area: settings.ts, admin.ts, logs.ts … (SRV-4)
│   ├── http.ts               # HttpError, multipart helper
│   ├── passwords.ts          # scrypt hashing, constant-time compare
│   ├── session.ts            # cookie sessions
│   ├── dataWrite.ts          # withDataWrite(): the backup/restore write barrier (BAK-8, BAK-12)
│   ├── logs.ts               # log store, server-log stream, retention job (§13)
│   ├── audit.ts              # audit onResponse hook, IP hashing (§13)
│   ├── backup.ts  zip.ts     # backup/restore and safe ZIP handling
│   ├── images.ts             # (if uploads) magic-byte validation and storage
│   ├── altcha.ts             # (if anonymous writes)
│   └── test/                 # *.test.ts + helpers.ts (+ fixtures/)
└── src/
    ├── main.tsx  App.tsx     # public UI root
    ├── agt-base.css          # AGT base stylesheet, copied unmodified from the spec repository (UI-16)
    ├── styles.css            # public styles; imports agt-base.css first
    ├── translations.ts       # public UI strings, all locales
    ├── components/           # public components; I18n.tsx (useI18n); useDialog.ts; Icons.tsx
    ├── lib/                  # framework-free logic + *.test.ts (validation.ts, api.ts, client.ts, settings.ts …)
    ├── admin/                # admin dashboard: main.tsx AdminApp.tsx *Panel.tsx admin.css i18n.ts context.ts
    │                         # incl. ServerLogPanel.tsx, AuditLogPanel.tsx (§13.6)
    └── embed/                # (if an embed) main.tsx and the embed page (EMB-1)
```

- **REPO-2** `.gitignore` and `.dockerignore` MUST exclude `.env`, `.env.*` (except `.env.example`),
  `config.yaml`, `data/`, `dist/`, `dist-server/`, `.test-build/`, `test-results/`, `playwright-report/` and
  `node_modules/`.
- **REPO-3** Shared logic that both the server and the browser need (validation, API types, formatting)
  MUST live in `src/lib/` and be imported by the server. Never duplicate a validation rule.

## 5. Server architecture

- **SRV-1** `server/index.ts` MUST be the only file that reads `process.env`, the filesystem location of the config
  file, or calls `listen()`. It MUST build an `AppContext` and pass it to `buildApp()`.
- **SRV-2** `buildApp(context, options)` in `server/app.ts` MUST return a fully configured Fastify instance
  without listening, so tests can use `inject()`. It takes `{ logger?, staticDir? }`.
- **SRV-3** **AppContext.** `server/context.ts` MUST export `interface AppContext` with these fields, every one
  `readonly`, plus the app's own services and state, named in camelCase:

  | Field | Holds |
  | --- | --- |
  | `config` | The resolved, immutable configuration (CFG-3) |
  | `configFile` | `{ path, text }`: the config file's path and its text as read at startup, `text` `null` without one. Backups read the file's current bytes from `path` when they run, never `text` (BAK-2) |
  | `db` | The main database handle. A restore swaps what it points at (SQLite) or closes and reopens its pool (Postgres), never the field |
  | `logs` | The log store (§13); a restore never swaps it |
  | `operations` | The operation lock (BAK-8; the BAK-12 implementation in Postgres apps) |
  | `setupPassword` | `AGT_<APP>_SETUP_PASSWORD`, or `null` when unset or empty (AUTH-5) |
  | `version` | The app version from `package.json` |
  | `secrets` | The app's other secrets (SEC-8), each `string \| null`, named after its variable without `AGT_<APP>_`, in camelCase (`AGT_DISPATCH_IAM_API_KEY` is `secrets.iamApiKey`); `{}` if there are none |

  Routes, services and jobs MUST read state only through the context (SRV-1), never through module-level variables.
- **SRV-4** **Repository.** All SQL MUST live in `server/repository/*.ts`, one module per area, named after it
  (`settings.ts`, `admin.ts`, `members.ts`, `logs.ts`, …), except the migration runner in `server/db.ts`. Queries MUST
  be parameterized; never build SQL from user input. Routes and services call repository functions; they do not
  contain SQL. SQLite repository functions are synchronous (`better-sqlite3`); Postgres ones are `async` and run
  multi-statement writes in `withTransaction()`.
- **SRV-5** Errors: handlers MUST throw `HttpError(statusCode, code, message, fields?)`, and one `setErrorHandler`
  MUST map every error to the error body ([API-6](#62-request-and-response-conventions)). Unexpected errors MUST be
  logged and returned as `500 { error: "internal", message: "An unexpected server error occurred." }`, never with stack
  traces or internal messages.
- **SRV-6** Logging uses pino as Fastify's logger, level from `server.logLevel`, and also feeds the server log
  ([§13](#13-logging)). MUST NOT log passwords, setup passwords, session tokens, cookies, HMAC keys, database
  passwords, raw client IP addresses or request bodies.
- **SRV-7** The server MUST handle `SIGTERM` and `SIGINT`: `await app.close()`, close the database, exit 0.
- **SRV-8** The server MUST refuse to start (exit 1, one clear log line) on an invalid config file, a database schema
  newer than the app supports, a missing required secret, an invalid setup password (AUTH-5), a failed `listen()`, a
  failed pre-migration snapshot (BAK-15), and every other case a rule sends here: a failed restore (BAK-11), a superuser
  database role (DATA-11), a newer control schema (BAK-12), an invalid Discord webhook URL (DSC-1) or an invalid embed
  origin (EMB-2).
- **SRV-9** Static files: the server MUST register `@fastify/static` on `dist/` with `index: false` and serve `GET /` →
  `index.html`, `GET /admin` → `admin.html`, redirect `/admin/` → `/admin`, and in apps with an embed `GET /embed` →
  `embed.html` (EMB-1). Hashed files under `/assets/` MUST get `Cache-Control: public, max-age=31536000, immutable`;
  everything else MUST get `no-store`.
- **SRV-10** Unknown routes MUST return `404` with the error body, not an HTML page.
- **SRV-11** `GET /api/health` MUST run a trivial database query and return `200 { "status": "ok" }`, or
  `200 { "status": "maintenance" }` without querying while its process is in the `restore` state (BAK-8, BAK-12). It is public, unauthenticated,
  not rate limited, and used by the Docker healthcheck.
- **SRV-12** **Route table.** Every `/api/` route MUST be one entry of `apiRoutes`, the `readonly RouteDefinition[]`
  that `server/routes.ts` exports. `buildApp()` MUST register every entry, and MUST NOT register an `/api/` route any
  other way. Outside it are only the static files (SRV-9) and `pageRoutes`, the app's non-API paths, which
  `server/routes.ts` also exports (`[]` if there are none).
  - **Areas.** Each area of the app has its service in `server/<area>.ts` and its routes in
    `server/<area>Routes.ts`, which exports `<area>Routes: readonly RouteDefinition[]`. `server/routes.ts` defines the
    core routes (health, public settings, the OpenAPI document, setup, the Admin's sign-in, session and password) and
    concatenates the area tables into `apiRoutes`.
  - **Page routes.** A non-API path, such as an image route (`/uploads/:name`, SEC-9) or an embed page (`/embed`), MUST
    be an entry of `pageRoutes` with the same fields except the OpenAPI metadata, `schema` (only `params` and
    `querystring`), `multipart` and `hide`. The authentication hook, the data-write barrier and the restore handling
    (BAK-8, BAK-12) treat it as they treat a table entry, so an image route declared `auth: 'viewer'` sets
    `request.member` and, since it reads the database and `uploads/`, is drained and answers `503 maintenance` during a
    restore; a page that only sends HTML (`/embed`) is served like the static files. Page routes are not in the OpenAPI
    document.
  - **Entries.** `RouteDefinition` MUST have these fields, and the app MUST NOT spread them over Fastify's route
    options instead:

    | Field | Value |
    | --- | --- |
    | `method` | `'GET' \| 'POST' \| 'PUT' \| 'PATCH' \| 'DELETE'` |
    | `url` | The path in Fastify syntax (`/api/events/:id`), under `/api/` (API-1) |
    | `auth` | `'none' \| 'admin' \| 'member' \| 'viewer'` (AUTH-9, MEM-5); `'admin'` only under `/api/admin/` |
    | `csrf` | Optional, only with `auth: 'none'`: `true` for a non-GET route that needs the CSRF header without a session (setup, sign-ins, SEC-5); `admin` and `member` writes always need it |
    | `writesData` | Whether it changes the main database or `uploads/` (BAK-8) |
    | `audit` | Optional: `true` for a GET route that is audited, such as a download or an export (LOG-11) |
    | `rateLimit` | Optional: its bucket (SEC-7): the name of a `rateLimits.*` key, or `'captcha'` for the fixed limit of captcha challenges, which has no key |
    | `hide` | Optional: `true` only for `GET /api/openapi.json`, which the document does not describe (API-11) |
    | `operationId`, `tag`, `summary` | Its OpenAPI metadata (API-11); `description` and `deprecated` (VER-10) are optional |
    | `schema` | Its TypeBox schemas: `params`, `querystring` and `body` where it has them, and `response` by status (API-10) |
    | `multipart` | Optional: the multipart body's parts, for the OpenAPI document (BAK-1, SEC-9) |
    | `prepare` | Optional: slow work done before the data write, such as asking AGT IAM (IAM-6); its result is `request.prepared` |
    | `handler` | `(context, request, reply) => body` (or a promise of it): returns the response body, throws `HttpError` (SRV-5) |

  - **Registration.** `buildApp()` MUST derive from each entry its OpenAPI `security` (API-11), the `default` error
    response (API-10), the rate limit, the authentication mode and the CSRF check (AUTH-9), the data-write barrier
    (BAK-8) and the audit (LOG-11). Tests MUST iterate `apiRoutes` (API-13, TEST-4), and a test MUST collect the
    routes registered on the app with an `onRoute` hook and assert that its `/api/` routes are exactly the entries of
    `apiRoutes` and its other routes those of `pageRoutes` and the static files, so a route registered any other way
    fails.

## 6. REST API and OpenAPI

### 6.1 Paths and methods

- **API-1** All API routes MUST live under `/api/`. Public routes: `/api/<resources>`. Admin routes:
  `/api/admin/<resources>`. Member routes (apps with members, §9.4): `/api/member/<resources>`. Auth and setup:
  `/api/setup`, `/api/setup/status`, `/api/admin/login`, `/api/admin/logout`, `/api/admin/session`, and for members
  `/api/member/login`, `/api/member/iam/login`, `/api/member/logout`, `/api/member/session` and
  `/api/member/password` (MEM-6, IAM-6). Paths MUST NOT have a version segment (see API-12).
- **API-2** Resources MUST be plural kebab-case nouns, with the standard verbs:

  | Operation | Method and path | Success |
  | --- | --- | --- |
  | List | `GET /api/admin/<resources>` | `200` array, or a page (API-8) |
  | Read | `GET /api/admin/<resources>/{id}` | `200` resource |
  | Create | `POST /api/admin/<resources>` | `201 { <resource>: {...}, notices: FieldError[] }` |
  | Replace | `PUT /api/admin/<resources>/{id}` | `200 { <resource>: {...}, notices: FieldError[] }` |
  | Partial update | `PATCH /api/admin/<resources>/{id}` (only if needed) | `200` as above |
  | Delete | `DELETE /api/admin/<resources>/{id}` | `204`, no body |
  | Action | `POST /api/admin/<resources>/{id}/<verb-or-field>` (e.g. `/status`) | `200` resource or result |

  `<resource>` is the singular camelCase name (`event`, `holiday`). `notices` are non-blocking validation
  warnings; the server MUST send `[]` when there are none.
- **API-3** Public endpoints MUST return only public fields. Define a separate public response schema so
  Fastify's serializer strips everything else (status, submitter data, internal timestamps).

### 6.2 Request and response conventions

- **API-4** Requests and responses with a body MUST be JSON (`application/json`) with camelCase property names, except
  file uploads and routes that return a file (images, backups, log exports). File uploads MUST use
  `multipart/form-data`, with structured data in a JSON-encoded field (e.g. `event`).
- **API-5** IDs MUST be lowercase RFC 9562 UUIDv4 strings ([DATA-6](#73-ids-times-and-files)). A malformed ID MUST
  return `404`, not `400`.
- **API-6** Every non-2xx response MUST have this body:

  ```json
  {
    "error": "validation_failed",
    "message": "The event is invalid.",
    "fields": [
      { "field": "name", "code": "required", "message": "Name is required." },
      { "field": "description", "code": "too_long", "message": "Description must be at most 4000 characters.", "params": { "max": 4000 } }
    ]
  }
  ```

  ```json
  { "error": "rate_limited", "message": "Too many requests. Try again in 42 seconds.", "params": { "retryAfterSeconds": 42 } }
  ```

  | Field | Type | Meaning |
  | --- | --- | --- |
  | `error` | string | Stable snake_case code; clients translate it (I18N-6) and may branch on it |
  | `message` | string | English text for humans, logs and API users; clients show it only for codes they do not know |
  | `params` | object, optional | Values the translated text needs (table below). Number, string or boolean values only |
  | `fields` | `FieldError[]`, optional | Only for field-level validation errors |

  A **`FieldError`** (also used for `notices`, API-2) is `{ field, code, message, params? }`: `field` is the request
  property (dotted for nested ones, e.g. `links.2`), `code` a field code from the table below, `message` English
  text, and `params` the values that code needs.

  | Field `code` | When | `params` |
  | --- | --- | --- |
  | `required` | Missing or empty | — |
  | `too_long` | Longer than allowed | `{ max }` (characters) |
  | `too_short` | Shorter than allowed | `{ min }` (characters) |
  | `out_of_range` | Number or date outside the allowed range | `{ min?, max? }` |
  | `too_many` | A list has too many items | `{ max }` |
  | `invalid_format` | Wrong format (UUID, date, time zone, portal code, …) | — |
  | `invalid_url` | Not an absolute `http:` or `https:` URL | — |
  | `not_allowed` | Not one of the allowed values | — |
  | `duplicate` | Must be unique and is not | — |
  | `mismatch` | Must equal another field and does not (e.g. password confirmation) | `{ other }` (field name) |
  | `same_as_setup_password` | The new admin password equals the setup password (AUTH-5) | — |
  | `email_not_allowed` | An email address where AGT IAM needs a Traveller Name (IAM-5) | — |

  An app MAY add field codes for checks this table does not cover, in the same snake_case form; they are listed with
  the error codes in the `ErrorBody` schema description (below). Standard codes and statuses:

  | Status | `error` | When |
  | --- | --- | --- |
  | 400 | `invalid_request`, `validation_failed`, `captcha_failed` | Schema or semantic validation failed |
  | 400 | `unknown_setting`, `invalid_setting` | Settings update with a key not in `EDITABLE_SETTINGS`, or an invalid value (CFG-8) |
  | 401 | `unauthorized`, `invalid_credentials`, `invalid_setup_password` | No/invalid session or wrong password |
  | 403 | `csrf`, `<feature>_closed` | Missing CSRF header; feature disabled by the admin |
  | 403 | `member_images_closed` | Members' own images are switched off (UPL-5) |
  | 403 | `forbidden` | A member's role is too low (MEM-1) |
  | 403 | `iam_disabled`, `app_access_denied` | AGT sign-in is off; AGT IAM does not authorize the traveller for this app (IAM-5) |
  | 403 | `local_sign_in_disabled` | Local sign-in is off while AGT sign-in is available (IAM-13) |
  | 404 | `not_found` | Unknown route, unknown or invisible resource |
  | 409 | `defined_in_config`, `conflict` | Setting locked by `config.yaml`; state conflict |
  | 409 | `image_in_use` | A member deletes their own upload that content they cannot change still uses (UPL-5) |
  | 409 | `managed_by_iam` | A change AGT IAM owns, to an AGT member (IAM-8) |
  | 409 | `discord_unavailable` | A test message to a Discord webhook that is off or not configured (DSC-5) |
  | 409 | `fetch_unavailable`, `fetch_running` | A list fetch without a source URL, or while another fetch of it runs (FET-5) |
  | 410 | `setup_complete` | First-run setup after the admin exists |
  | 413 | `file_too_large`, `field_too_large` | Upload limit exceeded |
  | 415 | `multipart_required`, `image_rejected` | Wrong content type or rejected file |
  | 422 | `archive_rejected` | Backup/import archive failed checks |
  | 429 | `rate_limited` | Rate limit hit; message says when to retry |
  | 500 | `internal` | Unexpected error |
  | 502 | `iam_bad_gateway` | AGT IAM failed or answered something the app does not understand (IAM-5) |
  | 503 | `setup_password_missing` | First run, but no setup password configured |
  | 503 | `maintenance` | A restore is running, or a write waited too long for a backup (BAK-8); sent with `Retry-After` |
  | 503 | `iam_unavailable` | AGT sign-in is on but not configured, or AGT IAM refused this app (IAM-5) |
  | 504 | `iam_timeout` | AGT IAM did not answer within `iam.timeoutSeconds` (IAM-5) |
  | 507 | `insufficient_space` | A snapshot was not written: too little free space in `backupsDir` (BAK-13) |

  Error codes whose text needs a value send it in `params`:

  | `error` | `params` |
  | --- | --- |
  | `rate_limited`, `maintenance` | `{ retryAfterSeconds }` (the `Retry-After` header is sent too) |
  | `file_too_large`, `field_too_large` | `{ maxBytes }` |
  | `defined_in_config` | `{ key }` (the setting key) |

  The table is the standard set, not an exhaustive list. Use a standard code whenever its situation applies.
  An app MAY add its own codes for situations the table does not cover (e.g. `file_required` for a multipart
  request without its file part); they follow the same snake_case form and status rules. The `ErrorBody`
  schema's `error` property SHOULD list every code the app returns, standard and app-specific, in its OpenAPI
  `description`, and the `FieldError` schema's `code` property every field code. Both schemas declare `params` as
  an optional object of string, number or boolean values.

- **API-7** Timestamps in API payloads MUST be ISO 8601 UTC strings ending in `Z`. Dates without a time MUST be
  `YYYY-MM-DD`.
- **API-8** Collections whose size is bounded by admin effort (events, holidays) MAY be returned as a plain
  array. Collections that can grow without bound (logs, submissions over time) MUST paginate with
  `?limit=<1..200>&cursor=<opaque>` and return `{ "items": [...], "nextCursor": "<opaque>" | null }`.
  - **Order** by a unique key that only grows (e.g. a log's `seq`), newest first. If the natural order is a
    column that is not unique (e.g. a timestamp), add the unique key as a tie-breaker. Then items written while a
    client pages never shift a page, and no item appears twice.
  - **Cursor:** the position after the last item returned, encoded opaquely (e.g. base64url of that item's `seq`).
    It does not expire. A cursor that cannot be decoded returns `400 invalid_request`. A cursor whose item has
    since been deleted (e.g. by retention) still works: the next page starts after that position.
  - `limit` defaults to `50`. `nextCursor` is `null` on the last page. Filters are sent again with every page;
    the server does not store them in the cursor.
- **API-9** The server MUST NOT set CORS headers or answer preflight requests with permission
  ([SEC-6](#103-csrf-and-cors)).

### 6.3 OpenAPI

- **API-10** Every route under `/api/` MUST declare TypeBox schemas for `params`, `querystring`, `body` (when
  present) and `response` (every success status, plus `default` referencing the shared `ErrorBody` schema).
  Request schemas MUST set `additionalProperties: false`, and this applies to `params` and `querystring` as well
  as `body`. With Fastify's default Ajv options (`removeAdditional: true`), unknown properties are then removed
  before the handler runs rather than rejected; an app MAY set `ajv: { customOptions: { removeAdditional: false } }`
  to reject them with `400 invalid_request` instead. Either way the handler never sees an undeclared property.
  Semantic validation (cross-field rules, translated
  messages) still runs through the shared validators in `src/lib/validation.ts`, after the schema check.
- **API-11** The server MUST register `@fastify/swagger` in `server/openapi.ts` **before** any route, with
  `openapi: { openapi: '3.1.0', info: { title: '<App Name> API', version: <package.json version> } }`.
  It MUST serve the generated document at `GET /api/openapi.json` (public, `hide: true` so it does not describe
  itself). Every route MUST set:
  - `operationId`: unique camelCase verb + noun (`listEvents`, `createAdminEvent`, `updateSettings`),
  - `tags`: `public`, `auth`, `admin`, or a resource name,
  - `summary`: one English sentence,
  - `security`: what the route really requires (AUTH-9, SEC-5), from this table:

    | Route | Needs | `security` |
    | --- | --- | --- |
    | Public reads and anonymous writes (e.g. `GET /api/events`, `GET /api/setup/status`, `POST /api/submissions`) | Nothing | `[]` |
    | `POST /api/setup`, `POST /api/admin/login` | CSRF header, no session | `[{ csrfHeader: [] }]` |
    | Other admin reads (`GET`) | Session | `[{ sessionCookie: [] }]` |
    | Other admin writes (including `POST /api/admin/logout`) | Session and CSRF header | `[{ sessionCookie: [], csrfHeader: [] }]` |
    | `POST /api/member/login`, `POST /api/member/iam/login` (§9.4) | CSRF header, no session | `[{ csrfHeader: [] }]` |
    | Other member reads (`GET`) | Member session | `[{ memberSessionCookie: [] }]` |
    | Other member writes (including `POST /api/member/logout`) | Member session and CSRF header | `[{ memberSessionCookie: [], csrfHeader: [] }]` |
    | `auth: 'viewer'` reads (MEM-5, e.g. an app's image route, SEC-9) | Nothing; a member session if present | `[{}, { memberSessionCookie: [] }]` |

    Define these values once (e.g. a `SECURITY` object in `server/openapi.ts`) and use them in every route.

  Declare the security schemes once:

  ```ts
  components: {
    securitySchemes: {
      sessionCookie: { type: 'apiKey', in: 'cookie', name: 'agt_<app_snake>_session' },
      csrfHeader: { type: 'apiKey', in: 'header', name: 'x-agt-request', description: 'Must be "1".' },
      // apps with members (MEM-10):
      memberSessionCookie: { type: 'apiKey', in: 'cookie', name: 'agt_<app_snake>_member_session' },
    },
  }
  ```

  Multipart and binary endpoints describe their parts/content types in the schema (`consumes`,
  `produces`, or `content` objects) so the document is complete.
- **API-12** The OpenAPI `info.version` equals the app version. A breaking API change (removed field, renamed
  route, changed semantics) MUST bump the app's major version (VER-3), after a deprecation period (VER-10), and be
  listed in `CHANGELOG.md` with an upgrade note (VER-9).
- **API-13** A server test MUST build the app, fetch `/api/openapi.json`, and assert that: every entry of `apiRoutes`
  (SRV-12) except `hide: true` ones appears in the document; every operation has a unique `operationId`, `tags`, a `2xx`
  response with a schema and a `default` error response; and the document's `openapi` field is `3.1.0`. The test SHOULD
  also assert that each operation's `security` is the API-11 value for its route (by path and method, as in the table),
  so a route documented as public or session-only cannot silently need more or less.
- **API-14** An interactive API UI (e.g. Swagger UI) is optional. If shipped, it MUST be bundled (no CDN),
  served only to a signed-in admin, and work under the unchanged CSP ([SEC-1](#101-response-headers)).

## 7. Data storage

### 7.1 Choosing the engine

- **DATA-1** Each app MUST support **exactly one** database engine, chosen at design time and recorded in the app
  registry, `AGENTS.md` and `README.md`. An app MUST NOT add support for the other engine later; changing engines is a
  major version with a documented migration path.
- **DATA-2** An app MUST use **SQLite** unless at least one of these is true, in which case it MUST use **PostgreSQL**:
  - expected data (excluding uploaded files) larger than ~10 GB,
  - sustained concurrent writes from many users (more than a few writes per second), not only one admin
    plus moderated public submissions,
  - more than one app process or replica needs to share the data,
  - the app needs Postgres-specific features (row-level locking under contention, `LISTEN/NOTIFY`, advanced
    full-text search, JSONB indexing).

  The app MUST write the deciding reason in `AGENTS.md`.

  A SQLite app runs exactly one app process per data directory; its operation lock (BAK-8) exists only in that
  process. A Postgres app MUST implement the shared operation lock (BAK-12) even when it runs one process, so it can
  run several processes or replicas without code changes. All processes of a Postgres app share one data directory
  (`dataDir`: uploads, backups, the BAK-11 marker), for example one Docker volume or a network filesystem with atomic
  rename, and the same database.

### 7.2 Migrations

- **DATA-3** Schema changes MUST be numbered plain-SQL files `server/migrations/NNNN_<description>.sql`, imported
  as text (esbuild `--loader:.sql=text`) and appended to `MIGRATIONS` in `server/db.ts`. A released
  migration MUST NOT be edited or reordered; a change MUST be a new one.
- **DATA-4** Migrations run automatically at startup, each in its own transaction, after the pre-migration snapshot
  (BAK-15). A database whose schema version is newer than the app supports MUST make the app refuse to start (SRV-8).
  Restoring an older backup runs the pending migrations on it.
- **DATA-5 (SQLite)** Apps MUST record the version in `PRAGMA user_version` and, on open, set
  `journal_mode = WAL`, `foreign_keys = ON` and `busy_timeout = 5000`. The database file MUST live in
  `storage.dataDir`. Apps MUST use `better-sqlite3`'s synchronous API and `db.transaction()`, and keep an
  `EXPECTED_TABLES` list used to check restored databases.
- **DATA-11 (PostgreSQL)** The PostgreSQL counterpart of DATA-5; until spec 5.1.0 it was also numbered DATA-5. The app
  MUST record versions in a `schema_migrations (version integer primary key, name text not null, applied_at timestamptz
  not null default now())` table. It MUST run all startup migrations under the migration lock, in the order BAK-12 gives
  (**Startup**), so concurrent starts are safe. It MUST use a single `pg.Pool` and wrap multi-statement writes in a
  `withTransaction(pool, async (client) => …)` helper that always releases the client. It MUST use `timestamptz` for
  instants, `uuid` for IDs and `text` rather than `varchar(n)`. The app's own tables, sequences, indexes and constraints
  MUST live in the `public` schema and nowhere else (no functions, triggers, views or extensions; BAK-3's allowlist
  rejects them); the log store uses `logs` (LOG-1) and the operation lock `control` (BAK-12). The app connects as the
  role `agt_<app_snake>`, which MUST NOT be a superuser and owns only the app database and its preview database; at
  startup the app refuses to start (SRV-8) if `SELECT rolsuper FROM pg_roles WHERE rolname = current_user` is true.

### 7.3 IDs, times and files

- **DATA-6** New records MUST get `crypto.randomUUID()` (UUIDv4), stored lowercase. Incoming IDs MUST be validated with
  a shared `isUuidV4()`. Auto-increment integers MUST NOT be used as public IDs. Legacy IDs from imports MAY be kept in
  a separate `legacy_id` column for redirects, but MUST NOT be a key.
- **DATA-7** Instants MUST be stored in UTC (SQLite: ISO 8601 text with `Z`; Postgres: `timestamptz`) and converted
  to the user's time zone only in the UI.
- **DATA-8** Every table MUST have `created_at` and `updated_at`, except pure join or log tables.
- **DATA-9** Uploaded files MUST be stored on disk under `storage.dataDir/<uploadsDir>` with server-generated
  names `<uuid>.<ext>`, never in the database and never under the client-supplied name. The database MUST store
  the ID, detected MIME type, size and SHA-256, plus the uploader and whether the upload is in use (UPL-1).
- **DATA-10** All persistent state (database, log store, uploads, automatic backups) MUST live under one data directory:
  `/app/data` in Docker (one named volume), `/var/lib/agt-<app>` for local installs. Postgres data lives in
  its own volume or cluster.

### 7.4 Uploaded files

An app that stores uploads (DATA-9) MUST follow all of this section; an app without uploads skips it. It lets the
Admin, and members who upload, see what is stored and take it down, and it keeps unused files from piling up in the
data directory and in every backup.

- **UPL-1** **What the app records.** Besides the ID, detected MIME type, size and SHA-256 (DATA-9), each upload row
  MUST store:
  - `created_at` and `updated_at` (DATA-8);
  - who uploaded it: `uploader_type` (`admin`, `member` or `anonymous`, e.g. a moderated submission, §11) and, for a
    member, `uploaded_by`, the member's ID. When the member is deleted (MEM-7), `uploaded_by` becomes null and
    `uploader_type` stays `member`: that pair is a deleted member;
  - `unused_since`: null while the upload is used (UPL-2), otherwise when it last became unused (for an upload that
    was never used, its upload time).
- **UPL-2** **Uses.** An upload is **used** while any content the app stores references it. Every version the app
  keeps and can show or bring back counts: revisions, drafts, content waiting for review, and deleted content that
  can still be restored.
  - **Recording:** the app MUST record each use in the database, for example in a join table
    `upload_uses (upload_id, target_type, target_id)`, or as a foreign key for a single cover image.
  - **Same transaction:** the app MUST update the uses, and set or clear `unused_since`, in the transaction of the
    content write that changes them.
  - **Found by the server:** uses found in content (e.g. image URLs in Markdown) MUST be found by the server when it
    saves, never taken from the client.
  - **Concurrent writes** (Postgres apps run writes in parallel, BAK-12): the uses reference the upload row by a
    foreign key, and a content write that adds a use updates that upload row (clearing `unused_since`), which locks
    it. Every delete of unused uploads (UPL-3, UPL-4's clean-up, UPL-5) checks the condition in the `DELETE`
    statement itself (e.g. `DELETE … WHERE id = $1 AND unused_since IS NOT NULL … RETURNING`) and removes only the
    files its `RETURNING` names, never selecting first and deleting after. A member's delete of an upload that is
    still in use (UPL-5) first locks the upload row (`SELECT … FOR UPDATE`), then checks the uses and deletes in the
    same transaction, so a content write that adds a use meanwhile waits for it. A content write that references an
    upload deleted in the meantime gets `400 validation_failed` with field code `not_allowed` (SEC-9), never a `500`.
  - **Content types:** the app chooses its content types (`target_type`, e.g. `event`, `article`) and names them in
    the Images tab (UPL-4).
- **UPL-3** **Unused uploads expire.** A background job MUST run at startup and then every hour (as LOG-15).
  - **What it deletes:** it MUST delete every upload whose `unused_since` is more than **24 hours** ago. The 24 hours
    are fixed, not a setting: they give a member time to finish the content an upload is for.
  - **Order:** it MUST delete the row first and the file after the commit (BAK-8; Postgres: the BAK-12 write procedure,
    step 3).
  - **Lock:** the job MUST be a data write, declared when it is registered (BAK-8), so it waits during a backup and
    pauses during a restore.
  - **Log:** each run that deletes anything MUST write one `info` server log entry (source `uploads`, LOG-7) with the
    count and the total bytes.
  - **Stray files:** a crash between a commit and a file delete leaves a file that no row names. The job MAY also
    delete files in `uploadsDir` that no row names and that are older than 24 hours (so a write in progress, which
    writes its file before its row, BAK-12, is never touched).
- **UPL-4** **The Images tab.** The admin dashboard MUST have an **Images** tab (UI-8), backed by these routes:

  | Route | Purpose |
  | --- | --- |
  | `GET /api/admin/images` | Uploads, newest first, paginated (API-8: `limit`, `cursor`; filters `unused=true` and `uploader=<member ID>`) |
  | `GET /api/admin/images/summary` | `{ count, totalBytes, unusedCount, unusedBytes }` |
  | `GET /api/admin/images/{id}/file` | The stored file, served as SEC-9 says, for the Admin's previews (the app's image route is `auth: 'viewer'` and never reads the Admin cookie, MEM-5) |
  | `DELETE /api/admin/images/{id}` | Deletes the upload, its uses and its file, whatever uses it; `204` |
  | `POST /api/admin/images/cleanup` | Deletes every upload that is unused at that moment, however recently; `200 { deleted, bytes }` |

  **Response fields.** An image in an admin response MUST have these fields:

  | Field | Content |
  | --- | --- |
  | `id`, `mimeType`, `sizeBytes`, `sha256`, `createdAt`, `unusedSince` | From UPL-1 |
  | `uploader` | `{ type, id?, username? }`; `type` is `admin`, `member`, `anonymous` or `deleted_member` |
  | `useCount` | The number of uses |
  | `uses` | At most 20 uses, each `{ targetType, targetId, title, status?, url? }`; `url` is the content's page in the public UI, if it has one |

  The Admin MUST see every upload and every use, whatever its visibility (SEC-9).
  - **Previews elsewhere in the dashboard:** wherever the admin UI shows content with uploads (e.g. a moderation queue,
    or a tab that reviews unpublished content), it MUST map each upload's URL to `GET /api/admin/images/{id}/file`
    before rendering. The mapping MUST run on top of the SEC-12 `urlTransform`, never instead of it: e.g. the admin
    wraps `markdownUrlTransform`, mapping upload URLs to `…/file` and passing every other URL through it unchanged. The
    stored content MUST NOT be changed.
  - **The list:** the tab MUST show the summary above a list with an **Unused only** filter. Each entry MUST show:
    - the image, scaled by the browser from `…/file` with `loading="lazy"` and a translated text alternative that
      gives its type, size and time (A11Y-3); the server makes no thumbnails (STACK-1);
    - its type, size, upload time (I18N-5) and uploader;
    - its uses as links, or **Unused** with the time it expires (UPL-3).
  - **Delete** MUST ask first (A11Y-2). The confirmation MUST say how many uses the image has and that the content will
    show a missing image.
  - **Remove unused images** MUST ask first. The confirmation MUST give the count and the bytes, and warn that images
    uploaded in the last 24 hours for unfinished content are removed too.
  - **Content keeps its text.** Deleting an upload MUST NOT rewrite stored Markdown (SEC-12): the image fails to load
    and shows the fallback. A structured reference (e.g. a cover image ID) MUST be emptied in the same transaction. If
    that changes a content row, the row's `version` changes as with any other change. The README MUST say what a delete
    does to each content type (DOC-1).
  - **Optional routes:** an app MAY add `POST /api/admin/images`, an upload by the Admin.
    It MAY also add `PUT /api/admin/images/{id}`, which replaces the file and keeps the ID and the uses:
    - the new file passes SEC-9 and gets a new type, size and SHA-256;
    - a different extension renames the stored file;
    - the confirmation says that published content changes at once, without a new version of it.
- **UPL-5** **Members' own images** (apps where members upload). While the dashboard setting
  `uploads.membersManage` (default `true`, CFG-6) is on, members MUST be able to manage their own uploads:

  | Route | Purpose |
  | --- | --- |
  | `GET /api/member/images` | The member's own uploads, newest first, paginated (API-8: `limit`, `cursor`; filter `unused=true`) |
  | `DELETE /api/member/images/{id}` | Deletes one of the member's own uploads, as UPL-4 deletes; `204` |

  - **Fields:** an item is `{ id, mimeType, sizeBytes, createdAt, unusedSince, inUse, uses }`. `uses` lists only the
    uses the member may read (SEC-9), so `inUse` can be true while `uses` is empty.
  - **When a member may delete:** while the upload is unused, or while every use (UPL-2, revisions and restorable
    deleted content included) is in content the member **created**. What a member's role lets them edit in other
    members' content does not count. So a member can take their image out of their own articles, including the
    article's older revisions, which then show the fallback (UPL-4). Otherwise the answer is `409 image_in_use`, and
    only the Admin can delete the image. An unknown ID, someone else's upload or the Admin's answers `404 not_found`.
  - **Off:** while the setting is off, both routes MUST answer `403 member_images_closed`. Uploading is unaffected.
  - **Public setting:** `GET /api/settings/public` returns `uploads: { membersManage }` (CFG-10).
  - **UI:** while the setting is on, the account menu (MEM-8) links to a **My images** page (e.g. `?page=images`,
    FE-4). The page has the list, the **Unused only** filter and **Delete** with a confirmation, as in the Images tab.
- **UPL-6** **Audit.** Of the routes above, the hook MUST audit every non-GET route (`DELETE`, `POST`, and the optional
  `PUT`; LOG-11). The `GET` routes, the lists and `…/file` included, MUST NOT be audited, apart from their 401, 403 and
  429 answers, so previews never fill the audit log. `details` name the upload ID, its detected type, its size and its
  use count, never file contents (LOG-14); a clean-up's give the count and the bytes.
- **UPL-7** **Backups and take-down.** Deleting an upload MUST NOT change existing backup archives, and restoring a
  backup made before the delete brings the upload back. The README MUST say so (DOC-1), and that removing a file for
  good (e.g. illegal content) means deleting the archives that contain it: downloaded backups and the snapshots under
  `backupsDir`, which the Admin deletes from the Backup & restore tab (BAK-16). A restore MUST keep each upload's
  `unused_since` as the backup has it, so uploads that were unused for more than 24 hours by then are deleted at the
  job's next run (UPL-3).
- **UPL-8** **Upgrading.** The migration that adds the UPL-1 columns MUST fill `uploader_type` from what the app knows
  (an upload whose uploader is unknown becomes `admin`), and set `unused_since` to the migration time for every upload
  that is unused then, so nothing expires sooner than 24 hours after the upgrade. The app's upgrade notes (VER-9) MUST
  say that unused uploads are deleted 24 hours after the upgrade, and that an operator who wants to keep them backs up
  first.

## 8. Configuration

### 8.1 Sources

- **CFG-1** Configuration MUST come from exactly these three sources:

  | Source | Contains | Location |
  | --- | --- | --- |
  | `config.yaml` | Every non-secret setting an operator chooses | Docker: `./config.yaml` mounted read-only at `/app/config.yaml`. Local: `/etc/agt-<app>/config.yaml` |
  | Process environment | Only the variables listed in CFG-2: operator secrets and first-run bootstrap values from `.env`, plus a few operational variables that the Dockerfile, systemd unit, Compose file or development and CI tooling set | `.env`: Docker `env_file: .env`, local `/etc/agt-<app>/.env` via systemd `EnvironmentFile=`. Others: where CFG-2's **Set by** column says |
  | Dashboard settings | Keys listed in `EDITABLE_SETTINGS`, stored in the `settings` table | Database |

  An operator writes only `config.yaml`, `.env` and dashboard settings. The launcher-set variables are part of the
  shipped Dockerfile, unit and Compose file; an operator changes them only by editing those files, and every one of
  them is overridden by its `config.yaml` key where CFG-2 names one.

- **CFG-2** Environment variables MUST be this set plus app-specific secrets (see below). Everything else that is not
  secret MUST go in `config.yaml` (CFG-1), never in an environment variable. The **Set by** column separates the
  operator's `.env` from the variables the launcher or tooling sets.

  | Variable | Set by | Purpose |
  | --- | --- | --- |
  | `AGT_<APP>_SETUP_PASSWORD` | Operator (`.env`) | First-run setup only ([§9](#9-authentication-and-first-run)) |
  | `AGT_<APP>_DB_PASSWORD` | Operator (`.env`) | Postgres apps only |
  | `AGT_<APP>_CONFIG_FILE` | Dockerfile / systemd unit | Path of `config.yaml` (default `./config.yaml`) |
  | `AGT_<APP>_DATABASE_HOST` | `docker-compose.yml` | Postgres apps only; default host when `database.host` is not in `config.yaml` |
  | `AGT_<APP>_SERVER_HOST` | Dockerfile | Listen address when `server.host` is not in `config.yaml` (the Dockerfile sets `0.0.0.0`; DEP-1) |
  | `AGT_<APP>_STATIC_DIR` | Development only | Override path to `dist/` |
  | `AGT_<APP>_TEST_DATABASE_URL` | Developer / CI | Postgres apps only; database for server tests (TEST-3). Never read by the production server |
  | `NODE_ENV` | Dockerfile / systemd unit | `production` |

  **App-specific secrets.** An app MAY add environment variables only for secrets the operator supplies (SEC-8;
  rare, because outbound requests are limited to the optional features of Principle 1). The standard app secrets are
  `AGT_<APP>_IAM_API_KEY`, the AGT IAM API key of apps with AGT sign-in (IAM-1), and the Discord webhook URLs of
  apps with Discord webhooks (DSC-1). They MUST be named `AGT_<APP>_<NAME>`, put in `.env`, and each
  listed in `.env.example` (DEP-4) and in the README's configuration reference, with what it is for.
- **CFG-3** `config.yaml` is validated at startup against a TypeBox schema in `server/config.ts`. Every key is
  optional and has a default. Unknown keys and invalid values MUST stop the server with a message naming the
  key (e.g. `Invalid config.yaml: server.prot: Unexpected property`). A missing file means "all defaults" and
  logs a warning. The app MUST NOT write to `config.yaml`.
- **CFG-4** `config.example.yaml` MUST document every key, commented out, with its default and a one-line
  description, grouped as in the template below. It MUST state that secrets go in `.env` and that the config file
  wins over the dashboard.
- **CFG-5** Apps MUST use these standard key names, and add app-specific groups after `site`:

  ```yaml
  # Config-file-only keys
  # server:
  #   host: 127.0.0.1            # default: AGT_<APP>_SERVER_HOST if set (0.0.0.0 in the Docker image), else 127.0.0.1
  #   port: <registry port>
  #   trustProxy: false          # true, or proxy IP/CIDR (string or list)
  #   logLevel: info             # fatal|error|warn|info|debug|trace|silent
  # storage:
  #   dataDir: data              # relative to the working directory
  #   databaseFile: agt-<app>.sqlite   # SQLite apps; relative to dataDir
  #   uploadsDir: uploads        # relative to dataDir
  #   backupsDir: backups        # relative to dataDir
  #   logDatabaseFile: logs.sqlite     # SQLite apps; log store (LOG-1), relative to dataDir
  # database:                    # Postgres apps only; password is AGT_<APP>_DB_PASSWORD in .env
  #   host: localhost
  #   port: 5432
  #   name: agt_<app_snake>
  #   previewName: agt_<app_snake>_preview   # scratch database for the restore preview (BAK-3)
  #   user: agt_<app_snake>
  # session:
  #   ttlHours: 12
  #   secureCookie: auto         # auto|true|false
  #   rememberMe: false          # apps with Remember me (MEM-11); also editable in the dashboard
  #   rememberMeDays: 30         # 1-90; also editable in the dashboard (MEM-11)
  # rateLimits:
  #   login:   { max: 10, windowMinutes: 15 }
  #   setup:   { max: 10, windowMinutes: 15 }
  #   adminUploads: { max: 120, windowMinutes: 15 }
  # altcha:                      # apps with anonymous writes; the HMAC key is generated (ALT-2), never configured
  #   cost: 5000
  #   challengeTtlSeconds: 600
  # iam:                         # apps with AGT sign-in (§9.5); the API key is AGT_<APP>_IAM_API_KEY in .env
  #   enabled: false             # also editable in the dashboard (IAM-1)
  #   localSignIn: true          # false: AGT accounts only, while AGT sign-in is available; also editable (IAM-13)
  #   baseUrl:                   # https://…; http:// only to a loopback host (IAM-2)
  #   appId:                     # the App ID AGT IAM registered for this installation
  #   timeoutSeconds: 10         # 1-30
  #   defaultRole: <least powerful role>   # role of a tier roleMap does not list
  #   roleMap: {}                # AGT IAM tier -> role, e.g. { WRITE: Editor, SUBADMIN1: Moderator } (IAM-7)
  # discord:                     # apps with Discord webhooks (§10.9); URLs are AGT_<APP>_DISCORD_*_WEBHOOK_URL in .env
  #   timeoutSeconds: 10         # 1-30 (DSC-2)
  #   <webhook>:
  #     enabled: false           # also editable in the dashboard (DSC-1); discord.enabled with one webhook
  # <list>:                      # apps that fetch a public list (§10.10)
  #   sourceUrl:                 # https://…; http:// only to a loopback host (FET-1)
  #   timeoutSeconds: 10         # 1-30
  #   maxBytes: 1048576          # 1024-10485760
  #   syncIntervalHours: 0       # 0 = only when the Admin asks; also editable in the dashboard (FET-1)
  # embed:                       # apps with an embed page (§10.11)
  #   allowedOrigins: []         # origins that may frame /embed, e.g. [https://*.example.org]; * = any (EMB-2)
  #
  # Keys that can also be set in the dashboard, except site.publicUrl (config file only); also iam.enabled,
  # iam.localSignIn, session.rememberMe*, discord.*.enabled and <list>.syncIntervalHours above
  # site:
  #   title: <App Name>
  #   supportUrl: https://www.nms-agt.com/support
  #   publicUrl:                 # config file only (CFG-5): apps that need absolute links (DSC-3, feeds)
  # uploads:
  #   maxImageBytes: 10485760    # capped at 10 MB
  #   membersManage: true        # apps where members upload: members manage their own images (UPL-5)
  # backup:
  #   maxZipBytes: 209715200
  #   maxUncompressedBytes: 1073741824
  #   maxEntries: 10000
  #   auto:                      # automatic snapshots (BAK-13, BAK-14)
  #     enabled: true
  #     intervalHours: 24
  #     keepScheduled: 7
  #     keepPreMigration: 3
  #     keepPreRestore: 3
  #     keepManual: 3
  #     minFreeBytes: 1073741824 # free space to leave on backupsDir's file system
  # logs:                        # retention (LOG-16)
  #   serverRetentionDays: 30
  #   serverMaxEntries: 100000
  #   auditRetentionDays: 365    # at least 30
  #   auditMaxEntries: 1000000
  ```

  **`site.publicUrl`** (apps that build links outside a request: Discord messages (DSC-3), feeds, upload links) is
  set only in `config.yaml`, because it describes the deployment, like `server.trustProxy`, and stored links and
  feed IDs depend on it: an absolute `http:` or `https:` URL without credentials, query or fragment, stored without
  a trailing slash. Unset by default; an invalid value refuses startup (CFG-3).

### 8.2 Dashboard settings and precedence

- **CFG-6** Every app MUST have a **Settings** tab in the admin dashboard. `server/config.ts` exports
  `EDITABLE_SETTINGS`: a map from dotted key (`site.title`) to `{ schema, default, description }`. Only these
  keys can be stored in the `settings` table (value as JSON). Each `schema` enforces the allowed values below;
  a value outside them is rejected with `400 invalid_setting` (CFG-8), and the same schema validates the key in
  `config.yaml` (CFG-3):

  | Key | Default | Allowed |
  | --- | --- | --- |
  | `site.title` | `<App Name>` | 1–100 characters |
  | `site.supportUrl` | `https://www.nms-agt.com/support` | An absolute `http:` or `https:` URL |
  | `<feature>.enabled` | `true` | Boolean (ALT-5) |
  | `iam.enabled` | `false` | Boolean; apps with AGT sign-in (IAM-1) |
  | `iam.localSignIn` | `true` | Boolean; apps with AGT sign-in and local members (IAM-13) |
  | `discord.<webhook>.enabled`, or `discord.enabled` with one webhook | `false` | Boolean; apps with Discord webhooks (DSC-1) |
  | `<list>.syncIntervalHours` | `0` | Integer 0–168; apps that fetch a public list (FET-1) |
  | `session.rememberMe` | `false` | Boolean; apps with Remember me (MEM-11) |
  | `session.rememberMeDays` | `30` | Integer 1–90; apps with Remember me (MEM-11) |
  | `<feature>.rateLimit.max` | `5` | Integer 1–10000 (anonymous writes, SEC-7) |
  | `<feature>.rateLimit.windowMinutes` | `60` | Integer 1–1440 |
  | `uploads.maxImageBytes` | `10485760` | Integer 1024–10485760 (10 MB, SEC-9) |
  | `uploads.membersManage` | `true` | Boolean; apps where members upload (UPL-5) |
  | `backup.maxZipBytes` | `209715200` | Integer 1024–2147483648 (2 GiB) |
  | `backup.maxUncompressedBytes` | `1073741824` | Integer 1024–8589934592 (8 GiB) |
  | `backup.maxEntries` | `10000` | Integer 1–100000 |
  | `backup.auto.enabled` | `true` | Boolean (BAK-14) |
  | `backup.auto.intervalHours` | `24` | Integer 1–168 |
  | `backup.auto.keepScheduled` | `7` | Integer 1–100 |
  | `backup.auto.keepPreMigration`, `backup.auto.keepPreRestore`, `backup.auto.keepManual` | `3` | Integer 1–100 |
  | `backup.auto.minFreeBytes` | `1073741824` | Integer 0–1099511627776 (1 TiB) |
  | `logs.*` | See LOG-16 | See LOG-16 |

  App-specific editable keys SHOULD declare their range in their schema the same way.
- **CFG-7** The effective value of a setting MUST be: **config file > dashboard > default**, computed in one
  place (`settingStates()` / `setting()` in `server/context.ts`). Every state MUST carry
  `{ key, value, source: 'config' | 'dashboard' | 'default', locked, default, description }`.
- **CFG-8** The server enforces precedence. `PUT /api/admin/settings` with `{ values: { key: value | null } }`
  rejects the whole request with `409 defined_in_config` (message: "`<key>` is defined in the configuration
  file and cannot be changed from the dashboard.") if any key is locked; `400 unknown_setting` for keys not in
  `EDITABLE_SETTINGS`; `400 invalid_setting` for schema failures. `null` resets to default. Any other code
  path that writes `settings` (restore, import, bulk update) MUST skip locked keys and report them.
- **CFG-9** The Settings tab MUST show locked keys read-only with the label "Set in the configuration file".
- **CFG-10** Settings the public UI needs MUST be exposed through `GET /api/settings/public`, which MUST return only
  non-sensitive values (title, support URL, feature flags, limits). Apps with AGT sign-in include `iam: { signIn }`,
  plus `localSignIn` in apps with local members (IAM-13) and `url` in apps that link to AGT IAM (IAM-1, IAM-10). Apps
  with Remember me include `rememberMe: { enabled, days }` (MEM-11). Apps where members upload include
  `uploads: { membersManage }` (UPL-5). Apps with `site.publicUrl` (CFG-5) MAY include it as `publicUrl` when it is set.

## 9. Authentication and first run

### 9.1 The admin account

- **AUTH-1** An instance MUST have at most one admin account, created by first-run setup (AUTH-5), in an `admin` table
  constrained to one row (`id INTEGER PRIMARY KEY CHECK (id = 1)` in SQLite; equivalent check in Postgres). The Admin
  MUST always sign in with its local password, never through AGT IAM. An app MAY add member accounts as §9.4 defines
  them; it MUST NOT have other users or self-registration. Public visitors are anonymous.
- **AUTH-2** Passwords MUST be hashed with Node's built-in scrypt: `N = 2^15, r = 8, p = 1`, 16-byte random salt,
  64-byte key, input normalized with NFKC, stored as `scrypt$N$r$p$<salt b64>$<hash b64>`. Plaintext passwords MUST NOT
  be stored or logged. scrypt needs about `128 · r · (N + p + 2)` bytes, which for these parameters is just over Node's
  default `maxmem` of 32 MiB, so a call without `maxmem` fails with `ERR_CRYPTO_INVALID_SCRYPT_PARAMS`. Every scrypt
  call, hashing and verifying, MUST pass the fixed options `{ N: 2 ** 15, r: 8, p: 1, maxmem: 64 * 1024 * 1024 }`;
  `maxmem` MUST NOT be computed from a stored hash.

  Verifying MUST first check the stored hash and reject it, **without calling scrypt**, unless all of these hold:
  - it has exactly six `$`-separated fields and the first is `scrypt`;
  - `N`, `r` and `p` are decimal integers without sign or leading zeros, and equal a supported parameter profile.
    The only profile is `N = 32768, r = 8, p = 1`; profiles MUST be listed in one constant in `server/passwords.ts`, and
    a new one MUST be added only together with the code that rehashes on the next successful login;
  - the salt and the hash are standard base64 that decodes to exactly 16 and 64 bytes.

  A stored hash that fails this check (corrupted, edited in the database, or from a crafted backup) can never verify:
  login and the current-password check of AUTH-4 MUST return the same `401 invalid_credentials` as a wrong password, and
  the server log MUST get an `error` (source `auth`, "The stored admin password hash is malformed or uses unsupported
  scrypt parameters."; never the hash itself). Recovery is AUTH-7.
- **AUTH-3** Admin passwords MUST be 12–1024 characters. The admin username MUST be trimmed of surrounding whitespace
  and MUST then be 1–64 characters (`400 validation_failed` otherwise; lengths here and in AUTH-5 count Unicode code
  points, as JSON Schema `maxLength` does); it MUST be stored as entered after trimming (no case folding or other
  normalization), so login compares the trimmed input with it exactly. Secrets (setup password, usernames) MUST be
  compared with a constant-time function that does not return early when the lengths differ: compare the SHA-256 digests
  of both values with `crypto.timingSafeEqual`, or pad both to the longer length, compare them, and only then also
  compare the lengths (as the reference implementation's `secretsEqual()` does). On login, the server MUST verify
  against a dummy hash when no admin exists, so timing does not reveal whether setup has run. It MUST return the same
  `401 invalid_credentials` for a wrong username or password.
- **AUTH-4** Changing the Admin's password (`POST /api/admin/password`, which requires the current password) MUST end
  every Admin session and start a new one for the caller.

### 9.2 First-run setup

- **AUTH-5** First run MUST be protected by a setup password read from `AGT_<APP>_SETUP_PASSWORD` in `.env`.
  The flow MUST be:
  1. `GET /api/setup/status` → `{ adminExists, setupPasswordConfigured }`.
  2. While no admin exists, `/admin` shows the setup screen: setup password, admin username, new password,
     confirmation. If the variable is unset or empty, the screen shows "Setup is unavailable:
     AGT_<APP>_SETUP_PASSWORD is not set. Set it in .env and restart." and `POST /api/setup` returns
     `503 setup_password_missing`.
  3. `POST /api/setup { setupPassword, username, password }` (CSRF header required, rate limited):
     `401 invalid_setup_password` if wrong; `400 validation_failed` if the username is empty, the password is
     too short, or **the password equals the setup password** (it cannot be reused); `410 setup_complete` once
     an admin exists, **even if the variable is still set**. On success it creates the admin, signs them in
     and returns `201 { username }`.
  4. The setup password never becomes the admin password and is never stored.

  **Startup check.** While no admin exists and `AGT_<APP>_SETUP_PASSWORD` is set and not empty, its value MUST be
  at most 1024 characters, measured as read from the environment, so it can be typed into a request that the schema
  below accepts. A longer value stops the server (SRV-8) with "AGT_<APP>_SETUP_PASSWORD is longer than 1024
  characters. Set a shorter value in .env and restart." An empty value still means "not set" (step 2). Once an admin
  exists the value MUST NOT be checked, only warned about (AUTH-6).

  Request size: the setup and login body schemas MUST cap `setupPassword` and `password` at 1024 characters
  (`maxLength`, matching AUTH-3) and `username` at 64. Fastify's `bodyLimit` for JSON requests SHOULD be at most
  2 MiB (`2 * 1024 * 1024`); multipart uploads are limited separately (SEC-9, BAK-1).
- **AUTH-6** After setup the operator MUST be told to remove the variable, in all four places:
  - the server log, once on success: "Admin account created. Remove AGT_<APP>_SETUP_PASSWORD from .env and
    restart.";
  - the server log, **at every startup** while an admin exists and the variable is still set (warning);
  - the admin dashboard, as a persistent warning banner while it is still set
    (`GET /api/admin/session` returns `setupPasswordStillSet`);
  - `README.md` and `.env.example`, in the First run section.
- **AUTH-7** The README's Troubleshooting section MUST document recovery from a lost admin password: restore a backup,
  or delete the admin row and sessions with the database CLI, set the setup password and restart.

### 9.3 Sessions

- **AUTH-8** Sessions MUST be opaque random tokens (32 bytes, base64url) in the cookie `agt_<app_snake>_session` with
  `HttpOnly`, `SameSite=Strict`, `Path=/` and `Secure` per `session.secureCookie` (`auto` = when the request is HTTPS,
  which needs `trustProxy` behind a proxy). Only the SHA-256 of the token MUST be stored, with an expiry of
  `session.ttlHours`. Admin sessions are never remembered or renewed: each ends `session.ttlHours` after sign-in.
  Expired sessions MUST be rejected and purged (e.g. whenever a new session is created). A backup MUST NOT contain
  sessions.
- **AUTH-9** All `/api/admin/*` routes except `login` MUST require a valid session (`401 unauthorized` otherwise),
  enforced by one `onRequest` hook in `server/authentication.ts`, not per route. In apps with members, the same hook
  MUST authenticate member routes (MEM-5).

### 9.4 Member accounts

Member accounts are optional. An app without members skips this section and §9.5. An app with members MUST follow
all of this section. Members sign in with a **local** account (a username and password the Admin creates), an **AGT**
account ([§9.5](#95-agt-sign-in)), or either; the app chooses which, and its README MUST say so. The Admin (AUTH-1) is
never a member, and a member is never the Admin.

- **MEM-1** **Members and roles.** Members MUST live in one table (its name is the app's choice, e.g. `members`) with at
  least: `id` (UUIDv4, DATA-6), `auth_source` (`local` or `agt_iam`), `username` (local members only), `password_hash`
  (local members only, AUTH-2), `role`, `is_active`, `created_at` and `updated_at`, plus the AGT columns of IAM-7 when
  the app has AGT sign-in. Roles are the app's own, an ordered list from least to most powerful (e.g. `Editor`,
  `Moderator`), and MUST be defined once in `src/lib/api.ts` with `roleAtLeast(role, minimum)`.
  - The server MUST authorize every member route with `roleAtLeast()` and answer `403 forbidden` when the role is too
    low. Hiding a control in the UI is never access control.
  - There MUST be no self-registration: the Admin creates local members (MEM-7), and AGT members are created by their
    first authorized sign-in (IAM-7).
- **MEM-2** **Security levels** (optional). An app that restricts what members read by AGT security level MUST give
  every member a `security_level`, an integer 0–5. A member at level *N* reads content whose level is at most *N*, and
  MUST NOT be able to read anything above it; visitors read at level 0. The app's other rules (e.g. drafts) still apply.
  The levels MUST have these names, translated in every locale (I18N-3):

  | Level | Name |
  | --- | --- |
  | 0 | Public |
  | 1 | Private |
  | 2 | Restricted |
  | 3 | Top Secret |
  | 4 | SLT Restricted |
  | 5 | SCC Restricted |

  The Admin sets a local member's level (default 0). An AGT member's level comes from AGT IAM at every sign-in
  (IAM-7), and the Admin MUST NOT be able to change it. A level the Admin changes ends all of the member's sessions
  (MEM-7); a level AGT IAM changes at sign-in ends the member's other sessions (IAM-7). Apps without security levels
  MUST NOT read or store them.
- **MEM-3** **Local credentials.** A local username MUST match `^[a-z0-9_.-]{3,64}$` and be unique (`400
  validation_failed` with field code `duplicate` otherwise). Sign-in MUST trim the entered username and lowercase it,
  then compare it with the stored one. An app that stores members' email addresses (unique, compared ignoring case) MAY
  also accept the email address in the username field. Local members' passwords MUST follow AUTH-2 (hashing and the
  stored-hash check) and AUTH-3 (12–1024 characters). A wrong username, a wrong password, a deactivated member and an
  AGT member signing in with the local form MUST all get the same `401 invalid_credentials`, and the server MUST verify
  against a dummy hash whenever there is no local hash to check, so timing does not tell them apart (AUTH-3).
- **MEM-4** **Sessions.** Member sessions MUST follow AUTH-8, with their own cookie `agt_<app_snake>_member_session`
  (same attributes as the Admin cookie) and their own table (`member_sessions`), holding only the SHA-256 of each
  token, the member's ID, the expiry (`session.ttlHours`; for AGT members also IAM-7) and, in apps with Remember
  me, whether the session is remembered (`remembered`, MEM-11). A deactivated member's sessions MUST be refused.
- **MEM-5** **Separation.** The one `onRequest` hook of AUTH-9 MUST also authenticate members. Each route in the
  route table MUST declare `auth: 'none' | 'admin' | 'member' | 'viewer'`:
  - `auth: 'admin'` routes MUST read only the Admin cookie, and `auth: 'member'` routes only the member cookie. One
    MUST NOT grant the other, and a request carrying both is judged by the route's mode alone.
  - `auth: 'viewer'` is for reads that anyone may make but that show a signed-in member more, such as the route
    that serves uploads (SEC-9). It MUST read the member cookie if one is sent and set `request.member`; without a
    valid member session it MUST answer as to a visitor, never `401`. It MUST NOT read the Admin cookie. It MUST be
    used only on `GET` routes.
  - A member route without a valid member session MUST answer `401 unauthorized`. Routes MUST NOT accept a bearer token.
  - Handlers MUST read `request.admin` or `request.member` and never inspect cookies.
- **MEM-6** **Member routes.** Member routes MUST live under `/api/member/` (API-1):

  | Route | Purpose |
  | --- | --- |
  | `POST /api/member/login` | `{ username, password }` (plus `rememberMe`, MEM-11): signs a local member in; `200` the member, sets the cookie. `403 local_sign_in_disabled` while local sign-in is off (IAM-13) |
  | `POST /api/member/logout` | Ends the session; `204`. With `{ allDevices: true }`, ends all of the member's sessions (MEM-11) |
  | `GET /api/member/session` | The signed-in member |
  | `POST /api/member/password` | `{ currentPassword, password }`: a local member changes their own password, which ends their other sessions; `200` the member. Required when the app has local members. An AGT member gets `409 managed_by_iam` |

  A member in a response MUST have at least `{ id, username, role, authSource }` (`authSource` is `local` or `agt_iam`;
  an AGT member's `username` is their Traveller Name), plus `securityLevel` in apps with security levels (MEM-2). Every
  non-GET member route, sign-in included, MUST require `x-agt-request: 1` (SEC-5). The sign-in and password routes MUST
  be rate limited with `rateLimits.login`, each route with its own counter (SEC-7). A sign-in that only creates a
  session is not a data write; one that also changes member data (e.g. a last-sign-in time, or IAM-6) is (BAK-8).
- **MEM-7** **The Members tab.** The admin dashboard MUST have a **Members** tab (UI-8), backed by these routes:

  | Route | Purpose |
  | --- | --- |
  | `GET /api/admin/members` | Members, newest first, paginated (API-8: `limit`, `cursor`, and `q` to search usernames) |
  | `POST /api/admin/members` | `{ username, role, password }` (plus `securityLevel`, MEM-2): creates a local member; `201 { member, notices }` |
  | `PUT /api/admin/members/{id}` | `{ role, isActive }` (plus `securityLevel`): `200 { member, notices }` |
  | `POST /api/admin/members/{id}/password` | `{ password }`: sets a local member's password; `200` the member |
  | `DELETE /api/admin/members/{id}` | Deletes the member and their sessions; `204` |

  Admin responses MUST add `isActive`, `createdAt` and `updatedAt`, and for AGT members `agtTravellerId` and
  `iamPermission` (IAM-7). An app MAY add fields (e.g. a display name). **Ending access:** setting a
  password, deactivating a member, and changing their role or security level MUST delete all of that member's
  sessions in the same transaction; deleting a member MUST delete them too. The app decides what happens to content a
  deleted member created, and its README MUST say so. An app MAY add `POST /api/admin/members/{id}/logout`, which signs a
  member out without deactivating them (MEM-11).
- **MEM-8** **Member UI.** The public UI MUST have a sign-in page (a deep link such as `?page=login`, FE-4) and, while a
  member is signed in, the account button in the header (UI-17) that shows the username and role and offers **Sign
  out**, **Sign out on all devices** in apps with Remember me (MEM-11), **My images** in apps where members upload
  (UPL-5), and, for local members, **Change password**. Every member string MUST be translated (I18N-3), and every member
  error code MUST have a string (I18N-6).
- **MEM-9** **Backups.** The member table is data: it MUST be backed up and restored with the database, password hashes
  included (the README warns about this, BAK-2). Member sessions MUST be handled exactly like `sessions`: never in a
  backup (BAK-2) and emptied by every restore (BAK-4 step 6.1), so a restore signs every member out.
- **MEM-10** **OpenAPI and logs.** The OpenAPI document MUST declare a third security scheme,
  `memberSessionCookie: { type: 'apiKey', in: 'cookie', name: 'agt_<app_snake>_member_session' }`, and use it as
  API-11's table shows. The audit log MUST record member requests with `actor_type: member` and the username as
  `actor` (LOG-10), and member 401 and 403 responses like admin ones (LOG-11).
- **MEM-11** **Remember me** (optional). An app with members MAY let members choose to stay signed in on a device.
  An app that offers it MUST follow all of this rule.
  - **Settings:** `session.rememberMe` (default `false`) and `session.rememberMeDays` (default `30`, 1–90) MUST be
    dashboard settings (CFG-6) that `config.yaml` can also set (CFG-5, CFG-7). `GET /api/settings/public` MUST return
    `rememberMe: { enabled, days }` (CFG-10).
  - **Sign-in:** `POST /api/member/login` (MEM-6) and `POST /api/member/iam/login` (IAM-6) MUST accept an optional
    `rememberMe` (boolean, default `false`). While `session.rememberMe` is off, the server MUST treat it as `false`. The
    Admin's sign-in MUST NOT have such a field: Admin sessions are never remembered (AUTH-8).
  - **Sign-in page:** while `session.rememberMe` is on, a checkbox **Keep me signed in on this device** MUST sit below
    the form, for local and AGT accounts alike (IAM-10). It MUST be unchecked whenever the page opens, its choice MUST
    NOT be kept between visits, and its help text MUST say not to use it on a shared device.
  - **Sessions:** a remembered session's row MUST say so (`remembered`, MEM-4), and its cookie's `Max-Age` MUST match
    its expiry (AUTH-8). A session without the box ticked behaves as MEM-4 says. Expiry and renewal MUST follow this
    table:

    | | Local members | AGT members |
    | --- | --- | --- |
    | Expiry at sign-in | The later of `rememberMeDays` from now and the MEM-4 expiry (`session.ttlHours` from now) | The later of `rememberMeDays` from now and the IAM-7 expiry (the earlier of `session.ttlHours` and `metadata.expiresIn` from now) |
    | Renewal | On an authenticated member request, once less than `rememberMeDays` − *r* remains, where *r* is the smaller of one day and half of `rememberMeDays`: the expiry moves to the later of `rememberMeDays` from now and its current value, and the cookie is sent again with the new `Max-Age`; the token stays the same. So it renews at most about once a day (twice a day at `rememberMeDays: 1`), and the session ends `rememberMeDays` after its last use | Never. The session ends at its expiry at sign-in |
    | Why | Their role and level live in the app, and a change ends their sessions at once (MEM-7), so a renewed session never keeps old access | Their role, tier and security level come from AGT IAM and are refreshed only at a sign-in (IAM-7). Renewal would let an active member keep old access indefinitely; a fixed end bounds it |

    So ticking the box never shortens a session, even when `session.ttlHours` is longer than `rememberMeDays`.
    Renewing writes only the session row, so it is not a data write (BAK-8).
  - **Turning it down:** these MUST apply whenever the **effective** value (CFG-7) changes, whether the Admin saves a
    value, resets the key with `null` (CFG-8), or `config.yaml` sets it. A dashboard change applies them in the
    same write; at startup the server applies them for the effective values, which covers `config.yaml`. They
    override the never-shorter rule above.
    - When `session.rememberMe` becomes off:
      - every remembered **local** session's expiry becomes at most `session.ttlHours` from now, and `remembered`
        is cleared;
      - every remembered **AGT** session is deleted. The app does not store `metadata.expiresIn`, so it cannot turn
        the session back into an ordinary one without letting it outlive what AGT IAM allowed (IAM-7). Those members
        sign in again.
    - When `session.rememberMeDays` becomes lower, every remembered session's expiry becomes at most the new number
      of days from now.
  - **Ending sessions:** every change that ends access (MEM-7) and turning `iam.enabled` off (IAM-8) MUST end remembered
    sessions like any other. A member's own password change (MEM-6) MUST keep the current session, still remembered if
    it was.
  - **Sign out on all devices** (MUST): `POST /api/member/logout` with the body `{ "allDevices": true }` MUST delete
    every session of the member, the current one included, clear the cookie and answer `204`. Without the body
    it ends only the current session, as today. It is a member write (API-11) that writes only session rows, so it
    is not a data write (BAK-8). The account menu (MEM-8) MUST offer **Sign out on all devices** for local and AGT
    members alike, behind a confirmation (A11Y-2). It is required because an AGT member has no other way to end
    their sessions: they cannot change their password in the app, and a change in AGT IAM ends no app session. An
    app without Remember me MAY offer it too.
  - **The Admin** (MAY): `POST /api/admin/members/{id}/logout` MUST delete every session of the member without
    deactivating them; `204`, or `404 not_found` for an unknown member. It is an admin write (API-11) and not a
    data write (BAK-8). The Members tab (MEM-7) MUST offer it as **Sign out**, behind a confirmation, for AGT members
    too (IAM-8).
  - **AGT members' trade-off:** the app MUST NOT call AGT IAM for an existing session, because IAM-9 leaves it no token
    or password to do so. A traveller whose access is removed or lowered in AGT IAM therefore keeps the access they had
    until their remembered session ends, at most the longer of `rememberMeDays` and `session.ttlHours` after their last
    sign-in. IAM-8 still applies: turning `iam.enabled` off deletes their sessions, and while AGT sign-in is unavailable
    they are refused.
  - **Logging:** the sign-in's audit `details` MAY add that Remember me was chosen, and a sign-out on all devices
    MUST say so (LOG-14). Tokens and expiries MUST NOT be logged.
  - **README:** the **Members** section (DOC-1) MUST describe Remember me, its two settings, **Sign out on all
    devices**, and, in apps with AGT sign-in, the trade-off above (IAM-12).
  - **Translations:** the checkbox, its help text, the sign-out action and its confirmation MUST have strings in every
    locale (I18N-3).
  - **Tests:** the app MUST have these tests.
    - **Server:**
      - with the setting off, `rememberMe: true` gives a normal session;
      - with it on, a remembered session gets the long expiry and the matching cookie;
      - a local member's remembered session is renewed by use, and an AGT member's is not: it outlives
        `expiresIn` and ends `rememberMeDays` after the sign-in;
      - no renewal and no new `Set-Cookie` while more than `rememberMeDays` − *r* remains, and renewal at
        `rememberMeDays: 1` too;
      - a remembered session never ends earlier than an ordinary one, e.g. with `session.ttlHours: 72` and
        `rememberMeDays: 1`;
      - turning the setting off (saved `false`, reset with `null`, or in `config.yaml` at startup) caps local
        sessions and deletes remembered AGT sessions; lowering the days caps every remembered session;
      - every MEM-7 change that ends access, and turning `iam.enabled` off, end remembered sessions;
      - `allDevices` ends every session of that member and no one else's, and needs the CSRF header;
      - the Admin's **Sign out**, if offered, ends a member's sessions without deactivating them, and a member
        session cannot call it;
      - a key set in `config.yaml` cannot be changed through the API (CFG-8).
    - **Browser (TEST-6):**
      - the checkbox shows only while the setting is on;
      - **Sign out on all devices** asks first, then signs the member out;
      - both pass the axe, dialog and layout checks.

### 9.5 AGT sign-in

AGT sign-in lets members sign in with their AGT account through **AGT IAM**, the AGT community's identity service.
It is optional and needs member accounts (§9.4). It is **off by default**, and while it is off the app makes no
outbound request. An app with AGT sign-in MUST follow all of this section. This section is also the contract of the
one AGT IAM endpoint the apps use: AGT IAM's own documentation is not published, so a change on the IAM side is
recorded here first.

- **IAM-1** **Configuration.**
  - `iam.enabled` MUST be a dashboard setting (CFG-6), default `false`.
  - `iam.baseUrl`, `iam.appId`, `iam.timeoutSeconds`, `iam.defaultRole` and `iam.roleMap` MUST be set only in
    `config.yaml` (CFG-5), because they decide where credentials go and what they grant.
  - The App ID's API key MUST be the secret `AGT_<APP>_IAM_API_KEY` in `.env` (CFG-2, SEC-8), never a config key.
  - The IAM prompts' variable names (`AGT_IAM_API_URL`, `AGT_IAM_APP_ID`, `AGT_IAM_API_KEY`, `AGT_IAM_BASE_URL`,
    `AGT_APP_ID`, `AGT_APP_API_KEY`, `APP_SESSION_SECRET`) MUST NOT be used.

  AGT sign-in is **available** while `iam.enabled` is on and `iam.baseUrl`, `iam.appId` and the API key are all set.
  - While it is on but something is missing, the server MUST log one `warn` at startup (source `config`) naming each
    missing item (`iam.baseUrl`, `iam.appId`, `AGT_<APP>_IAM_API_KEY`), never a value.
  - The Admin's API MUST return AGT sign-in's status, `{ enabled, available, missing }`, where `missing` lists
    `baseUrl`, `appId` or `apiKey`. It goes in one of two places:
    - as an `iam` field of the `GET` and `PUT /api/admin/settings` responses, when those are an object;
    - from `GET /api/admin/iam` (an admin read, API-11), when adding a field to those responses would change their
      shape, for example because they are a plain array (a breaking change, VER-3).
  - `GET /api/settings/public` MUST return `iam: { signIn }`, which is true while AGT sign-in is available (CFG-10).
    An app with local members MUST add `localSignIn`, which is false only while local sign-in is off (IAM-13).
    An app that links to AGT IAM (IAM-10) MUST add `url`, which is `iam.baseUrl` while `signIn` is true and absent
    otherwise. It is the address of a public service, not a secret.
  - The Settings tab MUST show the toggle (read-only when `config.yaml` sets it, CFG-9) and what is still missing, by
    the names above.
- **IAM-2** **The IAM client.** `server/iam.ts` MUST export `IamClient`, the only code besides the other clients of
  SEC-14 that makes an outbound request, built from the `AppContext` so tests can point it at a fake AGT IAM (IAM-11).
  - It MUST use Node's built-in `fetch`, so there is no new dependency (STACK-1).
  - `iam.baseUrl` MUST be `https://`. `http://` MAY be used only for a loopback host (`localhost`, `127.0.0.0/8`,
    `::1`), for tests. A URL with credentials, a query or a fragment MUST be refused at startup (CFG-3).
  - Every request MUST use `redirect: 'error'` and `AbortSignal.timeout(iam.timeoutSeconds * 1000)`, read at most
    64 KiB of the answer, and never be retried.
- **IAM-3** **The request.** The app MUST send at most one request per sign-in attempt, in this form:

  ```http
  POST <iam.baseUrl>/api/v1/auth/verify
  content-type: application/json
  accept: application/json
  x-api-key: <AGT_<APP>_IAM_API_KEY>

  { "identifier": "<Traveller Name>", "password": "<password>", "appId": "<iam.appId>" }
  ```

  - The key MUST go in `x-api-key`, never in `Authorization` (AGT IAM accepts both; the apps use one).
  - `identifier` and `password` MUST be the traveller's input, unchanged and untrimmed (IAM-6).
  - `appId` MUST always be `iam.appId`, never a value from the request.
  - AGT IAM compares the Traveller Name ignoring case and refuses email addresses.
- **IAM-4** **The `200` answer.** The app MUST read only these fields and ignore everything else:

  | Field | Rule |
  | --- | --- |
  | `authenticated`, `verified` | Both MUST be `true`; anything else is a refused sign-in (`401 invalid_credentials`) |
  | `traveller.agtTravellerId` | Required, a string of 1–200 characters: the member's key |
  | `traveller.travellerName` | Required, trimmed, then cut to 42 code points; not empty |
  | `traveller.securityLevel` | Only in apps with security levels (MEM-2): the string `"0"` to `"5"` (an integer 0–5 is accepted too); anything else refuses the sign-in |
  | `applicationAuthorization.isAuthorized` | MUST be `true` |
  | `applicationAuthorization.permissionAssigned` | The tier, trimmed: `NOACCESS` (in any case) or an empty tier is refused; any other tier is mapped by IAM-7 |
  | `applicationAuthorization.requestedAppId` | When present, MUST equal `iam.appId` |
  | `metadata.expiresIn` | Read the leading integer and its unit (`s`, `m`, `h` or `d`; none means seconds), so `"86400s (24h)"` is 86400 seconds. A number is seconds. A value that cannot be read is ignored |

  Ignored: `token`, `traveller.agtStatus`, every other `traveller` field, `applicationAuthorization.accessNotes`,
  the duplicate `metadata.expiresin`, `metadata.issuer`, `metadata.timestamp` and `censusSession`. AGT apps MUST be
  registered in AGT IAM **without** the `census:update` capability, so IAM sends no `censusSession`. If one arrives
  anyway, the app MUST NOT store, log or return it or its `censusToken`. An answer from the AGT IAM sandbox, with
  personal values replaced:

  ```json
  {
    "authenticated": true,
    "verified": true,
    "token": "<IAM token>",
    "traveller": {
      "travellerName": "ExampleTraveller",
      "agtTravellerId": "00000000-A0B0-0000",
      "agtStatus": "Active",
      "securityLevel": "4",
      "community": "Alliance of Galactic Travellers",
      "primaryNMSPlatform": "PC - Steam",
      "friendCode": "XXXX-XXXX-XXXXX",
      "primaryDiscordHandle": "",
      "surveyorTag": "Example01",
      "earliestRecordedContactDate": "15-Feb-2022",
      "censusRegistration": "Yes",
      "censusDate": ""
    },
    "applicationAuthorization": {
      "requestedAppId": "app02",
      "permissionAssigned": "SUBADMIN1",
      "isAuthorized": true,
      "accessNotes": "Granted permission tier: SUBADMIN1"
    },
    "metadata": {
      "issuer": "AGT-IAM",
      "expiresIn": "86400s (24h)",
      "expiresin": "86400s (24h)",
      "timestamp": "2026-12-01T12:00:56.073Z"
    }
  }
  ```

- **IAM-5** **Error answers.** From any other answer the app MUST read only the `error` field, and only when it is an
  upper-case code (`^[A-Z][A-Z0-9_]{0,63}$`). It MUST NOT log or return `message`, `travellerFound` (which confirms
  that an account exists) or anything else in the body. An answer from the AGT IAM sandbox, with personal values
  replaced:

  ```json
  {
    "authenticated": false,
    "error": "ERR_INVALID_CREDENTIALS",
    "message": "Invalid password or security token for Traveller record.",
    "travellerFound": "ExampleTraveller",
    "timestamp": "2026-12-01T12:05:44.883Z"
  }
  ```

  Each AGT IAM answer MUST map to one response (API-6):

  | AGT IAM answer | Response |
  | --- | --- |
  | `401 ERR_IDENTITY_NOT_FOUND` or `ERR_INVALID_CREDENTIALS`, a `401` without a code, or a `200` whose `authenticated` or `verified` is not `true` | `401 invalid_credentials`, the same as a wrong local password |
  | `200` with `isAuthorized` not `true`, or the tier `NOACCESS` or empty | `403 app_access_denied` |
  | `400 MISSING_CREDENTIALS`, or another `400` | `400 validation_failed` |
  | `400 INVALID_IDENTIFIER_FORMAT` (an email address) | `400 validation_failed` with the field error `{ field: 'travellerName', code: 'email_not_allowed' }` |
  | `400 MISSING_APP_ID`, `401 UNAUTHORIZED_APP`, `INACTIVE_APP` or `INVALID_API_KEY`, or any `403` (`FORBIDDEN_SCOPE`) | `503 iam_unavailable`, with a server-log `error` (source `auth`) naming the status and IAM's code only |
  | `429` (`RATE_LIMIT_EXCEEDED`) | `429 rate_limited`, with IAM's `Retry-After` in seconds (1–3600), or 60 when it sends none or a date |
  | Any other status, an answer over 64 KiB or not JSON, a `200` missing a required field or with an invalid `securityLevel`, a different `requestedAppId`, or a network error | `502 iam_bad_gateway`, with a server-log `error` (source `auth`) |
  | No answer within `iam.timeoutSeconds` | `504 iam_timeout`, with a server-log `error` (source `auth`) |

  Only IAM decides what counts as an email address: the browser and the server MUST NOT check for one
  before calling IAM.
- **IAM-6** **The sign-in route.** The app MUST serve `POST /api/member/iam/login` with `{ travellerName, password }`:
  `auth: 'none'`, `x-agt-request: 1` (SEC-5), its own counter on `rateLimits.login` (SEC-7), `writesData: true` (BAK-8).
  - **Body:** `{ travellerName, password }`, plus `rememberMe` in apps with Remember me (MEM-11).
  - **Input:** each value MUST be 1–42 code points. Any character MUST be accepted except control characters (`\p{Cc}`),
    so CR and LF are refused; quotes, commas, `+` and `\` are accepted. The values MUST be sent to IAM unchanged and
    never trimmed. The browser MUST check the same rules with the shared validator (FE-6).
  - **Order:** the route MUST take these steps in this order:
    1. `403 iam_disabled` while `iam.enabled` is off; `503 iam_unavailable` while it is on but not available
       (IAM-1).
    2. Call AGT IAM **before the data write and outside the write lock**, so a slow IAM never holds a backup or a
       restore (BAK-8, BAK-12). How the app arranges this is its choice.
    3. Inside the data write: find or create the member (IAM-7). Refuse a deactivated member with
       `401 invalid_credentials` and change nothing.
    4. Create the session and answer `200` with the member (MEM-6).
  - **Audit:** the audit entry's `details` MUST say "AGT sign-in", and MAY add that Remember me was chosen (MEM-11),
    and nothing more (LOG-14).
- **IAM-7** **AGT members.** An AGT member MUST have `auth_source = 'agt_iam'`, no username and no password hash, and
  these columns: `iam_traveller_id` (unique, `traveller.agtTravellerId`), `iam_traveller_name`, `iam_permission` (the
  last tier) and `iam_synced_at`.
  - **Created** by their first authorized sign-in, and MUST be found by traveller ID at every later one, which refreshes
    the name. A member the Admin deleted is created again at their next sign-in.
  - **Role:** MUST be set again at every sign-in. `iam.roleMap` maps a tier to one of the app's roles, matched exactly as
    IAM sends it (after trimming), case included. A tier the map does not list MUST get `iam.defaultRole`, which
    defaults to the app's least powerful role.
    - The tiers AGT IAM admins can assign are `NOACCESS`, `READ`, `WRITE`, `SUBADMIN1`, `SUBADMIN2` and `ADMIN`.
    - `config.example.yaml` MUST show a `roleMap` that uses these tier names, e.g.
      `{ WRITE: Editor, SUBADMIN1: Moderator, SUBADMIN2: Moderator, ADMIN: Moderator }`.
    - An `ADMIN` tier MUST NOT make anyone the installation Admin (AUTH-1).
  - **Security level:** in apps with security levels, MUST be set again at every sign-in from `traveller.securityLevel`
    (MEM-2).
  - A changed role or level MUST delete the member's other sessions, keeping only the one this sign-in creates. (When
    the Admin makes the change, MEM-7 deletes all of them.)
  - **Session:** it MUST end at the earlier of `session.ttlHours` and `metadata.expiresIn` (IAM-4). A remembered session
    instead ends at its MEM-11 expiry, at least `session.rememberMeDays` after the sign-in, and is never renewed
    (MEM-11). There MUST be no automatic re-sign-in: when a session ends, the traveller signs in again.
  - **What is stored:** only these columns, the role and the security level. Any other traveller field MUST have a
    stated purpose in the app's README and `AGENTS.md` (LOG-23). Traveller fields MUST NOT be logged, except the
    Traveller Name in the audit log, as the `actor` (LOG-10) or as the name of the member changed (LOG-14).
- **IAM-8** **The Admin and AGT members.**
  - IAM owns an AGT member's name, role, security level and password. The Admin MUST only be able to activate,
    deactivate or delete them, and sign them out where the app offers it (MEM-11). A change to anything else, or setting
    a password, MUST answer `409 managed_by_iam`.
  - Turning `iam.enabled` off in the dashboard MUST delete every AGT member's sessions in the same write. While AGT
    sign-in is not available, for whatever reason, AGT members' sessions MUST be refused. Their accounts and content
    stay, and they can sign in again once it is back.
- **IAM-9** **Secrets.** The traveller's password, AGT IAM's `token`, the API key and any `censusSession` MUST NOT
  be stored, cached, logged or returned: not in the database, not in a cookie (encrypted or not), not in
  `localStorage`, not in the client state. The password MUST go only to AGT IAM, once per attempt.
- **IAM-10** **UI.**
  - **Sign-in page:** while AGT sign-in is available and the app also has local members, a labelled radio group
    (**Local account**, the default, and **AGT account**) MUST sit above one form. For an AGT account the fields MUST be
    **Traveller Name** and **Password**, each with `maxLength` 42. With only one kind of account there is no choice
    to show. While local sign-in is off (IAM-13), the page MUST show only the AGT form, with no radio group and no
    mention of local accounts. While AGT sign-in is unavailable, the page MUST show only the local form, or, in an app
    with only AGT accounts, a translated notice that sign-in is unavailable.
  - **Remember me:** in apps with Remember me, its checkbox MUST show below the AGT form too (MEM-11).
  - **Account:** an AGT member's account menu MUST say that their password is changed with their AGT account, and MUST
    NOT show a password form.
  - **Link to AGT IAM** (SHOULD): travellers manage their AGT password on AGT IAM's own site, which has no
    separate reset page. While AGT sign-in is available, the app SHOULD link to `iam.baseUrl`, which the browser
    reads from `GET /api/settings/public` (`iam.url`, IAM-1):
    - on the sign-in page, under the AGT form: **Forgot your AGT password? Reset it at AGT IAM**;
    - in an AGT member's account menu, next to the note above: **Change your password at AGT IAM**.

    Both MUST open in a new tab with `rel="noopener noreferrer"`, and their texts MUST be translated in every locale
    (I18N-3). The browser follows the link; the server makes no request to it, so IAM-2 and SEC-14 do not change.
  - **Members tab:** AGT members MUST be marked, with their traveller ID and tier, and offer only activation,
    deactivation and deletion, and **Sign out** where the app offers it (MEM-11).
  - **Translations:** every error of IAM-5 MUST have a string in every locale (I18N-6); `app_access_denied` MUST say
    that the AGT account is not authorized for this app.
- **IAM-11** **Tests.** Tests MUST NOT call a real AGT IAM. They MUST start a **fake AGT IAM**, a small HTTP server on a
  loopback port that answers like the IAM-4 and IAM-5 examples, and point `iam.baseUrl` at it.
  - The server tests MUST cover: the request sent (IAM-3); every row of IAM-5's table; the timeout, a redirect and an
    oversized answer; the role map with its default; refused tiers; `expiresIn`; that nothing secret or personal
    reaches the logs (IAM-9); and that IAM is called outside the write lock (a backup completes while the fake IAM
    holds its answer).
  - The server tests MUST also cover IAM-13: with `iam.localSignIn` false and AGT sign-in available, a local sign-in
    gets `403 local_sign_in_disabled` whether or not the password is right; local sessions are deleted by saving
    `iam.localSignIn` as `false`, by saving `iam.enabled` as `true` while it is `false`, by a startup with
    `iam.localSignIn: false` in `config.yaml`, and when presented (a member route answers `401`, a `viewer` route
    as to a visitor), and none works again once AGT sign-in is turned off; with AGT sign-in unavailable, local
    sign-in works again whatever the setting says.
  - The browser tests (TEST-6) MUST start the fake IAM as a second `webServer` and cover: the sign-in page with and
    without AGT sign-in, and with local sign-in off (the AGT form only), an AGT sign-in, a refused tier, the Admin's
    view of an AGT member, and switching `iam.enabled` off.
- **IAM-12** **README.** The README MUST have an **AGT sign-in** section that covers:
  - how to set it up: register an App ID in AGT IAM without `census:update`, assign tiers, set the `iam.*` keys and
    `AGT_<APP>_IAM_API_KEY`, then turn it on;
  - the role map;
  - what is sent to AGT IAM and when, and what is stored;
  - what turning it off does;
  - `iam.localSignIn` (IAM-13): that turning it off leaves only AGT accounts on the sign-in page, signs local
    members out, and that local accounts work again whenever AGT sign-in is unavailable, so test instances keep it
    on;
  - with Remember me (MEM-11), that changes made in AGT IAM reach a remembered session only at the next sign-in,
    at most the longer of `session.rememberMeDays` and `session.ttlHours` later.

  The self-hosting guarantees (DOC-1) MUST say that the server makes no outbound request, **except** to AGT IAM while
  AGT sign-in is on.
- **IAM-13** **Local sign-in off.** An app with AGT sign-in and local members MUST have the setting `iam.localSignIn`, a
  dashboard setting (CFG-6), default `true`. Local members are mainly for testing; an instance whose members all use AGT
  accounts turns it off, so nobody confuses the two kinds of account.
  - **When it applies.** Local sign-in MUST be **off** while `iam.localSignIn` is `false` **and** AGT sign-in is
    available (IAM-1). In every other case it MUST be on, whatever the setting says: an instance never ends up with no
    way for members to sign in. The Admin's sign-in (AUTH-3) MUST NOT be affected.
  - **The server enforces it.** While local sign-in is off:
    - `POST /api/member/login` MUST answer `403 local_sign_in_disabled` after the CSRF and rate-limit checks and before
      it looks up the member or checks the password, so the answer says nothing about the account;
    - a local member's session MUST be deleted (below) and treated as no session, like an expired one: a member route
      answers `401 unauthorized`, and a `viewer` route answers as to a visitor (MEM-5);
    - the Admin MUST still be able to create local members and set their passwords (MEM-7).
  - **Ending sessions.** Local members' sessions MUST be deleted, remembered ones included (MEM-11), never
    just set aside to come back later:
    - by every settings write after which local sign-in is off when it was on before, in the same write: saving
      `iam.localSignIn` as `false` while AGT sign-in is available, or saving `iam.enabled` as `true` while
      `iam.localSignIn` is `false` and the rest of AGT sign-in is configured;
    - at startup, before the server listens, while local sign-in is off (a `config.yaml` or `.env` change takes
      effect only at a restart);
    - when one is presented while local sign-in is off, on a member or a `viewer` route (above).

    So when local sign-in comes back (AGT sign-in unavailable, or the setting `true` again), local members sign in
    again with their passwords.
  - **UI.** The sign-in page MUST show only the AGT form (IAM-10), read from `iam.localSignIn` in the public settings
    (CFG-10). The Settings tab MUST show the toggle (read-only when `config.yaml` sets it, CFG-9) with a translated
    note that it applies only while AGT sign-in is available. While local sign-in is off, the Members tab MUST say that
    local members cannot sign in. `local_sign_in_disabled` MUST have a string in every locale (I18N-6).

## 10. Security baseline

### 10.1 Response headers

- **SEC-1** Every response MUST carry this exact Content-Security-Policy (an embed page's HTML document changes only
  `frame-ancestors`, EMB-2). Apps MAY narrow it (e.g. drop
  `http:`/`https:` from `img-src` when they do not render external images) but MUST NOT widen it, and MUST
  NOT add `'unsafe-inline'`, `'unsafe-eval'` or any external host to `script-src`/`style-src`/`connect-src`.

  ```text
  default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' https: http: blob:;
  font-src 'self'; connect-src 'self'; media-src 'self'; worker-src 'self'; object-src 'none';
  base-uri 'self'; form-action 'self'; frame-ancestors 'none'
  ```

- **SEC-2** Every response MUST also carry `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY` (left out only on
  an embed page's HTML document while it may be framed, EMB-2), `Referrer-Policy: strict-origin-when-cross-origin`,
  `Cross-Origin-Opener-Policy: same-origin`.
- **SEC-3** API and HTML responses MUST carry `Cache-Control: no-store, no-cache, must-revalidate, max-age=0`,
  `Pragma: no-cache`, `Expires: 0` (hashed `/assets/` excepted, SRV-9).

### 10.2 Transport and proxies

- **SEC-4** Apps MUST serve plain HTTP only and document a TLS-terminating reverse proxy (Caddy example in
  `deploy/Caddyfile.example`). `server.trustProxy` MUST control `X-Forwarded-*` trust; default `false`. Because the app
  itself never encrypts, a default install MUST be reachable only from the host it runs on: `server.host` MUST default
  to `127.0.0.1` (CFG-5), and Compose MUST publish the port on `127.0.0.1` only (DEP-2). Inside the container the app
  listens on `0.0.0.0` (`AGT_<APP>_SERVER_HOST`, DEP-1), which the loopback-only published port keeps off the network.
  Making the app reachable from other machines is an explicit operator change, which MUST be documented in the README's
  *TLS and reverse proxies* section together with the proxy setup (DEP-10). The server SHOULD write one `warn`
  server-log entry (source `security`) per process, the first time a login or setup request arrives over plain HTTP from
  a non-loopback address, saying that credentials were sent unencrypted and that a TLS proxy is needed.

### 10.3 CSRF and CORS

- **SEC-5** Every state-changing request to `/api/setup`, `/api/admin/*` and `/api/member/*` (including login and
  logout) MUST carry `x-agt-request: 1`, otherwise `403 csrf`. Combined with `SameSite=Strict` cookies and no CORS, this
  blocks cross-site requests. The browser client MUST add the header automatically for non-GET requests.
- **SEC-6** Apps MUST NOT register `@fastify/cors` or send `Access-Control-Allow-*` headers.

### 10.4 Rate limits

- **SEC-7** Apps MUST register `@fastify/rate-limit` with `global: false` and apply per-route limits, configurable in
  `config.yaml`: login and password change (10 / 15 min; member sign-in, AGT sign-in and the member password change each
  count separately with the same limits, MEM-6), setup (10 / 15 min), admin uploads (120 / 15 min), every anonymous
  write (default 5 / 60 min, dashboard-editable), captcha challenges (60 / min, fixed, not configurable). Rate-limit
  responses MUST use the error body with `429 rate_limited`. Limits MUST be counted per client address: apps MUST keep
  the plugin's default key, `request.ip`, which honours `server.trustProxy` (SEC-4). Behind a proxy, a missing or wrong
  `trustProxy` makes every client share the proxy's address and therefore one limit.

### 10.5 Secrets

- **SEC-8** Secrets MUST live only in these places:

  | Location | Holds | In backups |
  | --- | --- | --- |
  | `.env` | Operator-supplied secrets: `AGT_<APP>_SETUP_PASSWORD`, `AGT_<APP>_DB_PASSWORD`, `AGT_<APP>_IAM_API_KEY` (IAM-1), the Discord webhook URLs (DSC-1), other `AGT_<APP>_<NAME>` secrets (CFG-2) | No (BAK-2) |
  | `app_secrets` table (main database) | Generated secrets that belong to the data, e.g. the ALTCHA HMAC key (ALT-2), created at startup, never by a request (BAK-8) | Yes, as part of the database |
  | `log_meta` table (log store) | The IP-hash key only (LOG-12) | No (LOG-17) |

  The admin password hash (AUTH-2) and session token hashes (AUTH-8) are stored in their own tables and are not
  secrets in this sense, but the README MUST still warn that backups contain the password hash (BAK-2). Secrets MUST NOT
  appear in `config.yaml` (which is copied into backups byte for byte, BAK-2), logs, API responses, the OpenAPI
  document, error messages or the client bundle. Config keys that would hold a secret MUST NOT exist.

### 10.6 User content

- **SEC-9** **Uploads.** Apps MUST accept only PNG, JPEG, WebP and GIF, detected by magic bytes, and MUST reject a
  declared `Content-Type` or extension that does not match the detected type. **SVG MUST NOT be accepted** (nor HTML,
  PDF, etc. unless the app's purpose requires it and this spec is extended). Each image MUST be at most 10 MB, enforced
  while streaming (`@fastify/multipart` limits). Stored files MUST be served with the detected `Content-Type`,
  `Content-Disposition: inline` and `nosniff`.
  - **Who may read an upload:** only these readers:
    - anyone who may read some stored content that uses it (UPL-2), under the app's own visibility rules: an image
      on a published page is public, and an image on a draft is visible to whoever may see that draft;
    - its uploader, if a member;
    - the Admin, through admin routes only: UPL-4's `…/file`, which the Images tab and every other admin preview
      use (UPL-4). The app's own image route MUST be `auth: 'viewer'` (MEM-5) and MUST NOT read the Admin cookie.

    Anyone else MUST get `404 not_found`, never `403`, so the upload's existence is not revealed.
  - **Referencing:** a content write may add a use (UPL-2) only of an upload its writer can read at that moment.
    Otherwise it MUST be refused with `400 validation_failed`, field code `not_allowed` on the content field. Without
    this check, a member could make a hidden image public by putting its ID in published content. An app MAY be
    stricter, e.g. refuse another member's upload.
- **SEC-10** **Archives.** Apps MUST read ZIPs only through `server/zip.ts`, which MUST reject absolute paths, `..`
  segments, symbolic links, too many entries, too large a total uncompressed size, and entries outside an allowlist of
  expected paths. Uploads MUST be streamed to a temp directory under `backupsDir`, and that temp directory MUST always
  be deleted afterwards.
- **SEC-11** **Rendering.** Apps MUST NOT use `dangerouslySetInnerHTML` for user- or admin-supplied content. React's
  escaping is the default defence.
- **SEC-12** **Markdown.** Apps MUST render Markdown only through one `src/components/Markdown.tsx` component using
  `react-markdown` + `remark-gfm` with: a remark plugin that turns raw HTML nodes into text, never
  `rehype-raw` or any plugin that creates elements from HTML; `urlTransform` that keeps only `http:` and
  `https:` URLs; external images rendered with `loading="lazy"`, `referrerPolicy="no-referrer"` and a fallback
  when they fail. Markdown MUST be stored exactly as written.
- **SEC-13** **Links.** User-supplied URLs MUST be accepted only with `http:`/`https:` schemes and rendered with
  `rel="noopener noreferrer"` and `target="_blank"`.

### 10.7 No outbound traffic

- **SEC-14** The server MUST NOT make outbound network requests (no `fetch`, webhooks, update checks,
  telemetry, avatar/image proxying, remote fonts). The exceptions are three optional features, each off by
  default, and nothing else:
  - **AGT sign-in:** while it is available (IAM-1), `IamClient` sends one request to AGT IAM per sign-in attempt,
    under the rules of IAM-2 and IAM-3;
  - **Discord webhooks:** while a webhook is available (DSC-1), `DiscordClient` posts the app's messages to it,
    under the rules of [§10.9](#109-discord-webhooks);
  - **a fetched public list:** `ListFetcher` downloads a list from the operator's `https://` URL when the Admin
    asks or on the schedule the Admin turns on, under the rules of [§10.10](#1010-fetching-a-public-list).

  A default install, with these features off, makes no outbound request. The client MUST load only same-origin files,
  except external images that authors put in Markdown where the app allows it; the README MUST say that visitors'
  browsers load those directly.

### 10.8 Containers and processes

- **SEC-15** The container MUST run as the non-root `node` user with `read_only: true`, `tmpfs: /tmp`,
  `security_opt: no-new-privileges:true`, and only the data volume writable. The systemd unit MUST use the
  hardening in [§18.2](#182-local-installation-ubuntu--debian).

### 10.9 Discord webhooks

Discord webhooks let an app post messages to Discord channels, for example a new article to a community channel or
"an item is waiting for review" to a staff channel. They are optional and **off by default**. An app with Discord
webhooks MUST follow all of this section. Discord is the only chat service apps post to; another one needs a spec
change first.

- **DSC-1** **Configuration.** Each webhook MUST have a short lowercase name (`announcements`, `staff`), which the
  app documents.
  - The webhook URL MUST be the secret `AGT_<APP>_DISCORD_<NAME>_WEBHOOK_URL` in `.env` (CFG-2, SEC-8), with `<NAME>`
    the name in UPPER_SNAKE_CASE, except that an app with a single webhook MAY name it `AGT_<APP>_DISCORD_WEBHOOK_URL`.
  - Each webhook MUST be switched by the dashboard setting `discord.<name>.enabled` (CFG-6), default `false`, except
    that an app with a single webhook MAY use `discord.enabled`. `discord.timeoutSeconds` (1–30, default 10) MUST be set
    only in `config.yaml` (CFG-5).
  - The URL MUST be `https://discord.com/api/webhooks/<id>/<token>` or the same on `discordapp.com`, with `<id>`
    digits and `<token>` letters, digits, `-` and `_`, and no query or fragment. `http://` MAY be used only for a
    loopback host (`localhost`, `127.0.0.0/8`, `::1`), for tests. Any other value MUST refuse startup with one line
    naming the variable, never its value (SRV-8). The `canary.discord.com` and `ptb.discord.com` forms some
    Discord clients copy are refused on purpose: the same webhook works on `discord.com`.
  - A webhook is **available** while its switch is on and its URL and `site.publicUrl` (CFG-5) are set. While it
    is on but something is missing, the server MUST log one `warn` at startup (source `config`) naming each missing
    item, never a value.
  - The webhook URLs MUST NOT appear in `config.yaml`, the database, backups, logs, API responses, error messages or
    the client bundle (SEC-8, LOG-9). A Discord webhook's token is its password: anyone who has the URL can post as
    the webhook.
- **DSC-2** **The client.** `server/discord.ts` MUST export `DiscordClient`, the only code besides the other clients
  of SEC-14 that makes an outbound request, built from the `AppContext` so tests can point it at a fake Discord
  (DSC-7).
  - It MUST use Node's built-in `fetch` (no new dependency, STACK-1) to `POST` JSON to the webhook URL.
  - Every request MUST use `redirect: 'error'` and `AbortSignal.timeout(discord.timeoutSeconds * 1000)` and read at
    most 64 KiB of the answer. The client MUST NOT retry; the sender does (DSC-4).
  - A result MUST be `ok`, or a reason code: `timeout`, `network`, `rate_limited` with Discord's wait, or
    `http_<status>`; never the answer's body or the URL.
- **DSC-3** **Messages.** An app MUST send only the messages its README lists.
  - A message MUST hold only what a visitor may read (API-3): public fields of public content. A staff message about
    content visitors may not read (a submission waiting for review, a restricted article) MUST hold at most what kind
    of item it is, its security level, its category or similar metadata, and a link; never its title, text or
    author.
  - Every body MUST set `allowed_mentions: { parse: [] }`, so no message can mention `@everyone`, a role or a user.
    User-supplied text MUST be escaped for Discord Markdown and cut to Discord's limits.
  - Links and image URLs MUST be absolute, built on `site.publicUrl`, never on a request's `Host`.
- **DSC-4** **The outbox.** A message MUST be queued in an outbox table in the same data write as the event that
  causes it (BAK-8), and sent later by a job outside any data write.
  - The job MUST run at least once a minute while a webhook is available, through the app's job runner, and never
    during a restore (BAK-8). It MUST send due messages one at a time and record each result in a short data write of
    its own.
  - Before sending, it MUST check again that the message may still be sent (the content still exists and is still
    visible at the level the message needs); if not, the row MUST be deleted without sending.
  - A message MUST be sent at most **5 times in all**, the first send included. Every send counts, `rate_limited`
    included, except that an app MAY leave `rate_limited` answers out of the count. After a failed send the next one
    MUST wait `min(3600, 60 × 2^(attempts − 1))` seconds, or on `rate_limited` Discord's `retry_after` (1–3600 seconds;
    the `Retry-After` header, else 60), and a `rate_limited` answer leaves the rest of the run for later. After the
    fifth failed send the row MUST be `failed` with the reason code.
  - A failure MUST NOT block, delay or undo the event that queued the message. Each event MUST send its message at
    most once: unpublishing, editing or publishing again sends nothing unless the app's README says so.
  - A restore MUST mark every `pending` row of the restored data `failed` with the reason `restored`, so restoring an
    old backup never sends old messages.
- **DSC-5** **The Admin's view.** `GET /api/admin/discord` (an admin read, API-11) MUST return, for each webhook, its
  name, `enabled`, `available`, `missing` (`webhookUrl`, `publicUrl`) and its outbox counts by status (`pending`,
  `sent`, `failed`). An app with a single webhook MAY return that webhook's status as the object itself, without the
  name. `POST /api/admin/discord/test` (`writesData: false`, CSRF, the `adminUploads` rate limit; body `{ webhook }` in
  apps with more than one) MUST send one test message at once and return `{ sent, error }` with the reason code, or
  `409 discord_unavailable` when the webhook is not available. The dashboard MUST show both on a **Discord** tab or in
  the Settings tab, with the failed messages' reasons.
- **DSC-6** **Logging.** The server log (source `discord`) MUST record each message that fails for good, with its
  reason code (`warn`). The test route MUST be audited (LOG-11) with its result. The URL, the token and message bodies
  MUST NOT be logged.
- **DSC-7** **Tests** MUST run against a fake Discord on a loopback port, never the real one, and cover: the URL check
  at startup, availability and the startup warning, the payload (public fields only, the staff rule, no mentions,
  absolute links), redirects refused, the timeout, the answer limit, the backoff and `retry_after`, the attempt limit,
  the check before sending, the outbox written in the event's transaction and sent outside it, the restore rule, and
  that no URL reaches a log, response or backup.

### 10.10 Fetching a public list

An app MAY keep a list (for example the AGT civilization directory) in step with a public file another AGT service
publishes. The fetch is optional, **off by default** in the sense that nothing is fetched until the Admin asks or
turns a schedule on, and an app that offers it MUST follow all of this section. A list is data, never code or
markup.

- **FET-1** **Configuration.** Each list MUST have a short name `<list>` (`civilizations`).
  - `<list>.sourceUrl` MUST be set only in `config.yaml` (CFG-5): an `https://` URL (`http://` only to a loopback host,
    for tests), without credentials or a fragment. A query is allowed. An invalid value MUST refuse startup (CFG-3).
    The app MAY default to the AGT service's own address; the README then MUST name it.
  - An empty `sourceUrl` (`''`) MUST turn fetching off: no route or job fetches, and the Admin's list says so. Without
    a default address, an unset `sourceUrl` does the same.
  - `<list>.timeoutSeconds` (1–30, default 10) and `<list>.maxBytes` (1024–10485760, default 1048576) MUST be set
    only in `config.yaml`.
  - `<list>.syncIntervalHours` (CFG-6, 0–168, default `0`) MUST be dashboard-editable; `0` means only when the Admin
    asks.
- **FET-2** **The client.** `server/listFetch.ts` MUST export `ListFetcher`, built from the `AppContext` so tests can
  point it at a fake server (FET-7).
  - It MUST send one `GET` per fetch with Node's built-in `fetch`: no cookies, no credentials, no `Authorization` or API
    key, and only an `accept` header for the expected type.
  - It MUST use `redirect: 'error'` and `AbortSignal.timeout(<list>.timeoutSeconds * 1000)`, and read at most
    `<list>.maxBytes`; a larger answer MUST fail the fetch. A status other than `200`, or a media type other than the
    ones the app expects (e.g. `text/csv`, `text/plain`, `application/json`), MUST fail it too. The client MUST NOT
    retry.
- **FET-3** **Parsing.** The answer MUST be checked as text (valid UTF-8, no NUL bytes, a BOM ignored), parsed in memory
  by the app's own parser in `src/lib/` (e.g. the RFC 4180 reader of `src/lib/csv.ts`), and every entry MUST be checked
  with the same validators as an entry the Admin types (REPO-3). A list with more entries than the app allows, or any
  entry that fails, MUST fail the fetch. Entries MUST be stored and shown as plain text: never as HTML or Markdown, and
  never followed as links unless they pass SEC-13.
- **FET-4** **Applying.** The changes MUST be computed outside the data write and applied in one data write (BAK-8);
  a failed fetch or parse MUST change no entry. The fetch status of FET-6 MUST be recorded either way, in a short data
  write of its own.
  - A fetch MUST NOT change **what users see**, so the remote service cannot publish into the app:
    - an entry the fetch adds MUST NOT be offered to users until the Admin selects it; the Admin's list marks it as new;
    - a change to an entry already stored (any field users see) MUST be held as a proposed change, shown on the Admin's
      list, until the Admin accepts it. An app whose key is the entry's whole visible content (e.g. a name and
      nothing else) has no such changes: a renamed entry arrives as a new entry, and the old one is no longer
      listed.
  - A fetch MUST NOT delete an entry or change one the Admin added by hand. An entry the list no longer has MUST be
    marked as no longer listed, and the Admin decides what happens to it.
  - Entries MUST be matched by a key the app documents (e.g. the name, NFC-normalized and lowercased).
- **FET-5** **Triggers.** A fetch MUST run only:
  - when the Admin asks: `POST /api/admin/<list>/sync` (an admin route, CSRF, the `adminUploads` rate limit,
    `writesData: true`), which answers with the fetch's result; or
  - from a job every `<list>.syncIntervalHours` hours while that setting is above 0, through the app's job runner,
    never during a restore (BAK-8).

  Both MUST make the request and parse the answer **before the data write and outside the write lock**, as IAM-6 does
  for AGT IAM, so a slow source never holds other writes, a backup or a restore (BAK-8, BAK-12); only applying the
  changes and recording the status are data writes. At most one fetch of a list MAY run at a time; the route MUST answer
  `409 fetch_running` while one runs. While fetching is off (FET-1) the route MUST answer `409 fetch_unavailable` and
  the job MUST do nothing.
- **FET-6** **Status and logging.** The Admin's list MUST show the last attempt, the last success, what it added,
  proposed and marked, and the reason code of the last failure (`timeout`, `network`, `http_<status>`, `too_large`,
  `media_type`, `invalid_text`, `invalid_entries`), all stored in the main database (FET-4). The server log (source
  `fetch`) MUST record each fetch: `info` with the counts, or `warn` with the reason code; never the answer's body. The
  sync route MUST be audited (LOG-11) with the counts.
- **FET-7** **Tests** MUST run against a fake server on a loopback port and cover: the URL check at startup, redirects
  refused, the timeout, the size limit, wrong status and media type, invalid text and entries (no entry changes, the
  status is recorded), new entries not offered until selected, changed entries held until accepted, entries never
  deleted, hand-added entries untouched, the request made outside the write lock, one fetch at a time, an empty
  `sourceUrl` turning fetching off, the job off by default and never during a restore.

### 10.11 Embeds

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
  - The default MUST be `[]` or AGT's own sites (`https://nms-agt.com`, `https://*.nms-agt.com`); with AGT's sites, the
    README MUST tell other operators to set their own list.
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

## 11. Anonymous input and ALTCHA

- **ALT-1** Any endpoint that accepts writes from anonymous visitors (submissions, reports, contact forms)
  MUST require a self-hosted ALTCHA proof-of-work solution **and** a rate limit (SEC-7). Apps with no
  anonymous writes MUST NOT include ALTCHA.
- **ALT-2** Server: `GET /api/altcha/challenge` MUST issue challenges with `altcha-lib` (SHA-256, cost and TTL from
  `altcha.*`). The HMAC key MUST be generated once (32 random bytes) **at startup**, after migrations and before the
  server listens, if `app_secrets` has none, and again at the end of a restore (BAK-4 step 5) if the restored data has
  none, and stored there (SEC-8); requests only read it, so `GET /api/altcha/challenge` never writes the main database.
  It MUST NOT be read from `config.yaml` or the environment. Each solved challenge MUST be accepted **once** (atomically
  insert each used challenge ID with its expiry into an `altcha_used` table and purge expired rows); expired challenges
  MUST be rejected with `400 captcha_failed` and a message telling the user to verify again.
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

## 12. Backup and restore

### 12.1 Archive format

- **BAK-1** Every app MUST provide **Backup & restore** in the admin dashboard, backed by
  `GET /api/admin/backup` (download) and `POST /api/admin/restore` (multipart `backup` file +
  `action=preview|restore`), and the automatic snapshots of [§12.4](#124-automatic-snapshots) (BAK-13).
- **BAK-2** A backup MUST be one ZIP named `agt-<app>-backup-<ISO timestamp with : and . replaced by ->.zip`, for
  example `agt-event-calendar-backup-2026-11-10T06-30-59-123Z.zip`:

  ```text
  manifest.json        # see below
  database.sqlite      # SQLite apps: online-backup snapshot, sessions (and member_sessions, MEM-9) deleted, VACUUMed, journal_mode DELETE
  database.dump        # Postgres apps: pg_dump --format=custom --schema=public --no-owner --no-privileges --exclude-table-data=sessions
                       #   (and --exclude-table-data=member_sessions in apps with members, MEM-9)
  uploads/<uuid>.<ext> # every stored upload
  config.yaml          # the current file, byte for byte, if one exists
  ```

  Snapshots (BAK-13) are the same archive under the name `agt-<app>-backup-<kind>-<timestamp>.zip`.

  `.env` and the log store (LOG-17) MUST NOT be included. For Postgres apps the log store is the `logs` schema of the
  same database (LOG-1), so `pg_dump` dumps only the app's `public` schema (DATA-11), which also leaves out the
  `control` schema of the shared operation lock (BAK-12). The README MUST warn that backups contain the admin password
  hash and generated secrets and need to be stored securely, and that operators restore only backups made by an AGT
  instance they trust: a Postgres restore runs the SQL in the dump, within the limits of BAK-3.

  `manifest.json` (UTF-8 JSON) MUST have exactly these fields:

  | Field | Type | Value |
  | --- | --- | --- |
  | `format` | string | `agt-<app>-backup` |
  | `formatVersion` | integer | `1` (BAK-7) |
  | `appVersion` | string | The app's SemVer version (VER-1) |
  | `schemaVersion` | integer | Database schema version (DATA-4) |
  | `createdAt` | string | ISO 8601 UTC, ending in `Z` (API-7) |
  | `files` | array | One `{ path, size, sha256 }` per archive entry **except `manifest.json` itself** |

  `path` is a relative POSIX path (`/` separators, no leading `/`, no `.` or `..` segments, no backslashes); `size`
  is the entry's uncompressed length in bytes; `sha256` is 64 lowercase hex digits. Every archive entry other than
  `manifest.json` MUST be listed, and every listed path MUST exist. Example:

  ```json
  {
    "format": "agt-event-calendar-backup",
    "formatVersion": 1,
    "appVersion": "2.2.0",
    "schemaVersion": 2,
    "createdAt": "2026-11-10T06:30:59.123Z",
    "files": [
      { "path": "database.sqlite", "size": 98304, "sha256": "<64 hex digits>" },
      { "path": "uploads/0b6c2f1e-7d4a-4c1e-9a52-3f0e8d2b6a71.webp", "size": 52144, "sha256": "<64 hex digits>" },
      { "path": "config.yaml", "size": 812, "sha256": "<64 hex digits>" }
    ]
  }
  ```

- **BAK-7** **Format compatibility.** `formatVersion` MUST change only when the archive layout or the manifest changes
  in a way an older app cannot read. An app MUST restore every `formatVersion` from `1` up to its own (older
  database schemas are migrated, BAK-4) and MUST refuse a newer one with `422 archive_rejected`. A change that
  makes the app write a new `formatVersion` is a MINOR app release if older backups still restore (VER-4).

### 12.2 Consistency and concurrency

- **BAK-8** **Operation lock.** Every app process MUST have one local lock with four states: `idle`, `backup`, `restore`
  and `restore_failed` (BAK-11; it answers requests like `restore`). In a SQLite app it is the whole lock. In a Postgres
  app the database enforces the lock for every process (BAK-12): the local state follows the shared state and decides
  what requests are answered, while database locks decide which requests and writes may run.
  - A backup or restore MUST start only from `idle`; otherwise it MUST return `409 conflict` ("A backup or restore is
    already running.") without doing anything. The one exception is the recovery restore of BAK-11, which starts
    from `restore_failed`. The pre-restore backup (BAK-4) runs under the restore's own lock.
  - **Draining.** Entering a state MUST wait for the requests and jobs that the state stops and that are **already in
    progress**: for `backup`, every data write (below); for `restore`, every `/api/` request, every page route that
    reads the database or `uploads/` (SRV-12) and every background job. New ones that the state stops are held from the
    moment the state is entered (`backup`) or refused (`restore`). The drain lasts up to 30 seconds. If something is
    still running then, the operation MUST be abandoned: the lock returns to `idle`, nothing has changed, and the
    request gets `409 conflict` ("The server is busy. Try again."). A **data write** is any request or background job
    that changes the main database or `uploads/`, whatever its HTTP method; session rows (login, logout, expiry purges)
    are not data writes, because backups never contain sessions (AUTH-8) and a restore replaces them anyway. Every route
    MUST declare it in its route table entry (`writesData: true | false`, SRV-12), and every job when it is registered;
    the barrier MUST be applied from that declaration, never from the method. All writes to the main database and
    `uploads/` MUST go through `withDataWrite(fn)` (`server/dataWrite.ts`), which applies the barrier (SQLite: the
    in-flight counter; Postgres: the BAK-12 write procedure) and marks the call with `AsyncLocalStorage`. Every
    repository and upload function that writes the main database or `uploads/` MUST check that mark and throw outside
    it, so an undeclared write fails in tests instead of slipping past a backup. Log store writes
    (`server/repository/logs.ts`, §13) and session writes are not data writes: they MUST NOT check the mark. Log store
    writes run outside `withDataWrite()` (LOG-3). Session writes MAY run outside it, except where a rule ties them to a
    data write (MEM-7, IAM-8, AUTH-4): then they run inside it, in the same transaction. Generated secrets are created
    at startup (ALT-2, SEC-8), never by a request. SQLite apps count data writes with an in-flight counter that each
    such request or job increments when it starts and decrements when it ends, including on error, and drain a restore
    with a second counter of every `/api/` request (except `GET /api/health`), page route that reads the database or
    `uploads/`, and job. Postgres apps drain through database locks instead (BAK-12), which cover every process: the
    write lock for a backup, the activity lock and then the write lock for a restore. The process that runs the
    operation also drains its own requests with the local counters, because its own locks never block it.
  - **During `backup`:** reads proceed. A new data write MUST wait for the lock to return to `idle`, for up to 30
    seconds, and then proceed. Past 30 seconds it MUST return `503 maintenance` with `Retry-After: 10`.
  - **During `restore`:** every `/api/` request except `GET /api/health`, and every page route that reads the database
    or `uploads/` (SRV-12, such as the image route), MUST return `503 maintenance` with `Retry-After: 10` and the
    message "Maintenance in progress. Try again in a moment." `GET /api/health` MUST return
    `200 { "status": "maintenance" }`, so Docker does not restart the container mid-restore (SRV-11). Background jobs
    MUST pause. HTML, static files and page routes that only send HTML (`/embed`) are still served.
  - Clients MUST show `503 maintenance` as a non-blocking "Maintenance in progress" notice (FE-5) and retry the
    request once after `Retry-After`; they MUST NOT treat it as a sign-out.
- **BAK-9** **Consistent snapshot.** A backup MUST start only after the drain (BAK-8) has finished (Postgres: once the
  backup holds the exclusive write lock, BAK-12), and MUST be created entirely while the `backup` state holds: the
  database snapshot (SQLite `db.backup()`; Postgres `pg_dump`) and the copy of `uploads/` MUST be taken with no data
  write in between, so every upload the snapshot references is in the archive with the content it had at that moment.
- **BAK-12** **Shared operation lock (Postgres apps).** The processes of a Postgres app coordinate through the database.
  They MUST use these three advisory locks, which PostgreSQL enforces across every process; the shared state row only
  decides how requests are answered.

  | Lock | Key | Held by |
  | --- | --- | --- |
  | Operation lock | `(0, hashtext('agt_<app_snake>_operation'))` | The backup or restore owner, exclusive, for the whole operation, so only one runs at a time |
  | Activity lock | `(0, hashtext('agt_<app_snake>_activity'))` | Every process, **shared**, while it has any `/api/` request (except `GET /api/health`) or job in progress; the restore owner, **exclusive**, while it works |
  | Write lock | `(0, hashtext('agt_<app_snake>_writes'))` | Every data write, **shared**, for its whole duration; the backup or restore owner, **exclusive**, while it works |

  PostgreSQL grants an exclusive request only when every other session holding the lock has released it, and queues
  new shared requests behind a waiting exclusive one. So taking the write lock exclusively drains the writes in
  progress in every process and holds back new ones, and taking the activity lock exclusively does the same for
  every request and job, however long a process is paused. A session's own locks never block it, so the owner's
  process drains its own requests with its local counters (BAK-8). Locks MUST always be taken in the order operation,
  activity, write, and released in reverse, so no two holders can wait for each other. Advisory locks belong to one
  database; every check of `pg_locks` MUST include `database = (SELECT oid FROM pg_database WHERE datname =
  current_database())`.

  - **Control connection.** Each process MUST open one dedicated `pg.Client` (not from the pool) at startup and keep it
    open for the life of the process. The owner holds the locks it takes on it, so they survive the pool being closed
    and recreated during a restore (BAK-4). A follower MUST reconnect it if it drops.
  - **Control schema.** The `control` schema MUST have its own numbered migrations in
    `server/migrations/control/NNNN_*.sql`, listed in `CONTROL_MIGRATIONS` and recorded in
    `control.schema_migrations` (same columns as DATA-11's `schema_migrations`). They are separate from the app's
    migrations because a restore replaces the app's schema but never this one. `0001_operation.sql` is:

    ```sql
    CREATE TABLE control.operation (
      id integer PRIMARY KEY CHECK (id = 1),
      state text NOT NULL CHECK (state IN ('idle', 'backup', 'restore', 'restore_failed')),
      generation bigint NOT NULL,
      owner uuid,                  -- process running the operation (crypto.randomUUID() at startup)
      started_at timestamptz,
      pre_restore_backup text,     -- file name, set once BAK-4 step 3 has written it
      admin_session_hash text,     -- BAK-11 recovery session: SHA-256 of the restoring admin's session token,
      admin_username text,         --   their username,
      admin_session_expires_at timestamptz  --   and that session's expiry (AUTH-8)
    );
    INSERT INTO control.operation (id, state, generation) VALUES (1, 'idle', 0);
    ```

    A later spec or app version MUST change the control schema only by adding a migration, never by editing a released
    one. `pg_dump` excludes the `control` schema (BAK-2), and restore never touches it (BAK-4).
  - **Startup.** Each process MUST run these steps on its control connection before it listens or runs jobs:
    1. Take the **migration lock** `pg_advisory_lock(0, hashtext('agt_<app_snake>_migrations'))` (session level;
       it waits for another starting process). Everything up to step 6 runs under it, so processes that start
       together set up and migrate one at a time.
    2. `CREATE SCHEMA IF NOT EXISTS control` and `CREATE TABLE IF NOT EXISTS control.schema_migrations (…)`, then
       run the pending `CONTROL_MIGRATIONS`, each in its own transaction. A control schema newer than the app knows
       stops the server (SRV-8).
    3. Refuse to start if the BAK-11 marker file exists or `control.operation.state` is `restore_failed`.
    4. Run the pending `LOG_MIGRATIONS` (LOG-1).
    5. If app migrations are pending, take the pre-migration snapshot (BAK-15) as the operation owner, and finish
       that operation. If **Starting an operation** answers `409` (another process holds the operation lock, or
       `state` is `backup` or `restore`, e.g. a scheduled snapshot), wait a second and try again, still under the
       migration lock; only a failure of the snapshot itself refuses startup (BAK-15), and `restore_failed` was
       refused in step 3. Then run the pending app migrations (DATA-4, DATA-11) while holding the shared write lock with `state` `idle`
       (as for any data write, below), so they never run during a backup or restore; if the state is not `idle`,
       release the write lock, wait a second and try again.
    6. Release the migration lock, read `control.operation` and set the local state (**Following**).
  - **Activity lease and admission.** Each process MUST hold the activity lock **shared** on its control connection
    while at least one `/api/` request (except `GET /api/health`), page route that reads the database or `uploads/`
    (SRV-12) or job is in progress in it, counted with an in-flight counter. **Every** new request and job MUST be
    admitted through the process's control-connection queue (calls on it are serialized), before its handler starts:
    1. If the counter is 0, take the lease: `SET lock_timeout = '30s'`, then
       `SELECT pg_advisory_lock_shared(0, hashtext('agt_<app_snake>_activity'))`. While a restore owner is waiting
       for or holding the lock exclusively, this waits behind it; on a timeout the request gets `503 maintenance`
       (a job retries later).
    2. Read `SELECT state, admin_session_hash, admin_session_expires_at FROM control.operation WHERE id = 1`, even
       when the lease is already held, and set the local state from it.
    3. Admit by state:

       | State | Admitted |
       | --- | --- |
       | `idle`, `backup` | Every request and job |
       | `restore` | Nothing new (the restore request itself was admitted before it started the restore) |
       | `restore_failed` | Only `GET /api/admin/session`, `POST /api/admin/restore` and the snapshot routes BAK-11 lists, from the recovery session (BAK-11): the SHA-256 of the request's session token equals `admin_session_hash` and `now()` is before `admin_session_expires_at`. The restored `sessions` table is never consulted. No job is admitted |

       Anything not admitted MUST get `503 maintenance` and never reach its handler.
    4. An admitted request or job increments the counter and decrements it when it ends, including on error. When
       the counter returns to 0, the process runs `pg_advisory_unlock_shared(…activity)`.

    A request admitted from `idle` before an owner's state update commits is in progress, and the owner's exclusive
    request drains it; a request that reads `restore` is refused even while other requests keep the lease open,
    because PostgreSQL grants a session's repeated request for a lock it already holds.

    **Lock holds on one connection.** A backup or restore request is itself admitted under its process's lease, so
    the owner's control connection holds the activity lock shared (the lease) and then, for a restore, exclusive.
    PostgreSQL counts the two separately: `pg_advisory_unlock(…activity)` releases the owner's exclusive hold once,
    at **Finishing**, and the lease's shared hold is released once, by step 4. This is the same for a normal and a
    recovery restore.

    If the control connection fails, the lease is gone: the process MUST abort every `/api/` request in progress
    (`503 maintenance`, through an `AbortSignal` that handlers and file streams honour), pause its jobs, and
    answer new ones with `503` until it has reconnected and taken a new lease.
  - **Every data write** (BAK-8: requests and background jobs, through `withDataWrite()`) MUST run inside the activity
    lease, on one client from the pool, in this order:
    1. `SET lock_timeout = '30s'`, then `SELECT pg_advisory_lock_shared(0, hashtext('agt_<app_snake>_writes'))`. On
       a lock timeout (SQLSTATE `55P03`) return `503 maintenance` with `Retry-After: 10` (a job retries later).
    2. `BEGIN`, then `SELECT state FROM control.operation WHERE id = 1`, and act on it:
       - `idle`: continue.
       - `backup`: a backup has started but its owner does not hold the write lock yet. Roll back, unlock, wait one
         second and go back to step 1, until the state is `idle` or 30 seconds have passed since the write started;
         then return `503 maintenance` with `Retry-After: 10`. This keeps BAK-8's promise that a write during a
         backup waits.
       - `restore` or `restore_failed`: roll back, unlock and return `503 maintenance` at once.

       This check inside the lock is what keeps writes out after an owner fails or before a process has seen the new
       state.
    3. Write new upload files, change the database, `COMMIT`, then delete the files of removed uploads.
    4. In a `finally`: `SELECT pg_advisory_unlock_shared(…)`, `RESET lock_timeout`, and release the client
       (`client.release(err)` destroys it after an error).

    The shared lock is session-level, so it covers the file work after `COMMIT` too. If the client's connection
    fails at any point, its lock is gone: the write MUST stop at once and touch no more upload files. Writes MUST
    NOT write the main database or `uploads/` any other way.
  - **Starting an operation.** The owner MUST run these steps on its control connection:
    1. `pg_try_advisory_lock` on the operation lock; if it fails, return `409 conflict` (BAK-8).
    2. In one transaction, `UPDATE control.operation SET state = <'backup' or 'restore'>, generation = generation +
       1, owner = <this process>, started_at = now() WHERE id = 1 AND state = 'idle'` (a recovery restore: `WHERE
       id = 1 AND state = 'restore_failed' AND admin_session_hash = <caller's hash>`, BAK-11). A restore also stores
       the recovery session (BAK-11) in `admin_session_hash`, `admin_username` and `admin_session_expires_at`, so it
       exists even if the owner dies (a recovery restore keeps the stored one). If no row was updated, return
       `409 conflict`.
    3. A restore takes the activity lock exclusively: `SET lock_timeout = '30s'`, `pg_advisory_lock(…activity)`.
       Once it has it, no request or job runs in any other process.
    4. Both take the write lock exclusively, with the same timeout. Once the owner has it, no write runs in any
       process.

    On a timeout in step 3 or 4, set `state` back to what it was (`idle`, or `restore_failed` for a recovery
    restore) and return `409 conflict` ("The server is busy. Try again."). **Every** exit after step 1, including
    each `409` and every error, MUST release the locks this owner took, in reverse order, in a `finally`.
  - **Finishing.** The owner MUST set `state` to `idle` and clear `pre_restore_backup` and the three recovery session
    columns (or set `state` to `restore_failed` and keep them, BAK-11), then release the write lock, the activity
    lock if it holds it, and the operation lock. Requests and writes waiting for a lock then read the state: on
    `idle` they proceed; on `restore_failed` they get `503 maintenance`.
  - **Owner connection loss.** The owner MUST listen for `error` and `end` on its control connection. Either one during
    an operation MUST fail it **at once**, because PostgreSQL has released its locks: kill the `pg_dump` or `pg_restore`
    child (`SIGTERM`, then `SIGKILL` after 5 seconds), stop all file work (check an abort flag before every file
    operation), and answer the request with `500 internal`. A backup leaves the data unchanged; a restore enters
    `restore_failed` in that process and writes the BAK-11 marker. The owner MUST NOT continue an operation on a new
    connection.
  - **Following.** Every process MUST read `control.operation` at least once a second on its control connection (it MAY
    also `LISTEN` for a `NOTIFY` from the owner) and set its local state to match, which decides the `503 maintenance`
    answers of BAK-8 and the health status (SRV-11). A process MUST read it and set its local state **before** it starts
    listening or running jobs (**Startup**, step 6). After a restore, each process MUST close and recreate its `pg.Pool`
    before it serves `/api/` requests again, so no connection keeps state from the replaced schema. Polling only decides
    the answers: the activity lock, not the poll, keeps every request out of a restore.
  - **Owner failure.** If a process sees `state` `backup` or `restore` while no session holds the operation lock,
    the owner died. Check with `SELECT 1 FROM pg_locks WHERE locktype = 'advisory' AND granted AND database =
    (SELECT oid FROM pg_database WHERE datname = current_database()) AND classid = 0 AND objid =
    hashtext('agt_<app_snake>_operation')::oid AND objsubid = 2` (no row: not held). Then it MUST act on the state:
    - `backup`: nothing has changed; it sets `state` to `idle`.
    - `restore`: the data may be half replaced; it sets `state` to `restore_failed`, writes the BAK-11 marker naming
      `pre_restore_backup` (or `null` if step 3 had not finished), and writes a server log `error` (source `backup`).
    It MUST use a conditional `UPDATE … WHERE generation = <seen generation>` so only one process acts. Until then,
    writes stay out because the state is not `idle` (step 2 above).
  - Sessions are rows in the shared database, so ending all sessions (BAK-4 step 6) ends them in every process.

### 12.3 Restore

- **BAK-3** Restore MUST first run a **preview** that validates without changing anything: manifest format
  and checksums (BAK-2, BAK-7), only expected paths, size and entry limits, database integrity
  (SQLite: `PRAGMA integrity_check` on the extracted file; Postgres: the steps below), schema version (older → will
  be migrated; newer → refused),
  required tables, every upload through the image checks, and the admin row's password hash, if there is one,
  through the AUTH-2 check (a hash that fails it is rejected with `422 archive_rejected`, because it could never
  sign in). The preview MUST report counts, warnings and how the
  backup's `config.yaml` differs from the current one.

  **Postgres preview.** A Postgres dump can only be checked by restoring it, so the preview MUST do that in the preview
  database `database.previewName` (default `agt_<app_snake>_preview`), which installation creates, owned by the app role
  (DEP-3, DEP-6). Previews MUST run one at a time, in these steps: take
  `pg_try_advisory_lock(0, hashtext('agt_<app_snake>_preview'))` on a pool client, else `409 conflict`.
  1. **Allowlist.** Read the table of contents with `pg_restore --list`. Every entry MUST be one of these, or the
     archive is rejected with `422 archive_rejected` naming the first entry that is not:

     | Entry type | Allowed when |
     | --- | --- |
     | `SCHEMA - public`, `COMMENT - SCHEMA public` | Always; removed from the list, never restored |
     | `TABLE`, `TABLE DATA` | Schema `public`, name in `EXPECTED_TABLES` or `schema_migrations` |
     | `SEQUENCE`, `SEQUENCE OWNED BY`, `SEQUENCE SET`, `DEFAULT`, `CONSTRAINT`, `FK CONSTRAINT`, `INDEX` | Schema `public` |
     | Any entry in schema `logs` or `control`, and `SCHEMA - logs` / `SCHEMA - control` | Dumps made before 6.0.0 (`logs` before 5.1.0); removed from the list with the warning that log tables are ignored |

     Everything else, including `FUNCTION`, `PROCEDURE`, `TRIGGER`, `EVENT TRIGGER`, `VIEW`, `MATERIALIZED VIEW`,
     `EXTENSION`, `ACL`, `RULE`, `POLICY`, `TYPE`, any other schema and any `OWNER` change, is rejected. Write the
     remaining entries to a list file; restore and BAK-4 both use exactly that list.
  2. **Empty the preview database:** `DROP SCHEMA IF EXISTS public CASCADE; CREATE SCHEMA public;` as the app role.
  3. **Restore** with `pg_restore --dbname=<preview> --no-owner --no-privileges --exit-on-error
     --single-transaction --use-list=<list>`, under the same size limits as the archive, and a 10-minute timeout
     (`SIGTERM`, then `SIGKILL`).
  4. **Check** there: `schema_migrations` gives the schema version; every table in `EXPECTED_TABLES` exists; the
     admin row's hash passes AUTH-2; foreign keys hold (the restore re-created them); every upload the data
     references is in the archive.
  5. **Clean up** in a `finally` (step 2's statements) and release the lock. A process also MUST empty the preview
     database at startup, after a preview cut short by a crash, but only while holding the same preview lock: it
     calls `pg_try_advisory_lock` on it and, if another process holds it, skips the cleanup (that preview empties
     the database in its own `finally`). It MUST NOT drop the preview schema without the lock.

  The app role is not a superuser (DATA-11), so even a dump that passes the allowlist can only create and fill
  tables in the two databases that role owns.

  `action=restore` re-uploads the archive and MUST run the full preview validation on that upload again before it
  changes anything. It MUST NOT rely on an earlier preview, so there is no preview token or server-side state
  between the two requests.
- **BAK-4** Restore MUST then run these steps in order:
  1. Validate the upload (BAK-3). On any rejection, stop: nothing has changed.
  2. Take the `restore` lock and drain (BAK-8; Postgres apps: in every process, BAK-12). If the drain does not
     finish within 30 seconds, return `409 conflict` ("The server is busy. Try again.") without changing anything.
  3. Write an automatic pre-restore backup, the `pre-restore` snapshot
     `<backupsDir>/agt-<app>-backup-pre-restore-<timestamp>.zip` (BAK-13), kept as BAK-14 says (Postgres apps: then
     store its file name in `control.operation.pre_restore_backup`, BAK-12). Postgres apps
     also write the **rollback list**: `pg_restore --list` of that backup's own dump, run through the BAK-3
     allowlist, saved beside it with `.list` in place of `.zip` and deleted together with the backup.
     A table of contents is specific to its archive (each line starts with that archive's dump IDs), so the
     incoming archive's list can never be used for the pre-restore dump. If the pre-restore dump fails the
     allowlist, stop with `500 internal` before step 4: nothing has changed. If BAK-13's free-space check fails,
     stop with `507 insufficient_space` before writing anything, release the lock and return to the previous state:
     nothing has changed. An instance on a small disk sets `backup.auto.minFreeBytes: 0` to need only the space of
     the snapshot itself.
  4. Replace the database and the uploads:
     - SQLite: prepare the new files beside the live ones, checkpoint and close `context.db`, rename the live files
       aside, rename the new ones into place, and reopen `context.db`.
     - Set-aside paths are the live names plus `.restore-old-<timestamp>` (same timestamp format as BAK-2), for example
       `agt-event-calendar.sqlite.restore-old-2026-11-10T06-30-59-123Z` and `uploads.restore-old-…`, so they never
       collide with a path an earlier restore left behind.
     - Postgres: close the `pg.Pool` (`await pool.end()`), run `pg_restore --clean --if-exists --single-transaction
       --no-owner --no-privileges --exit-on-error --use-list=<list>` with the list the preview wrote from the
       allowlist (BAK-3), and create a new pool. Then rename the uploads directories
       as for SQLite.
  5. Run pending migrations, then a **health check** on the restored data: `PRAGMA integrity_check` returns `ok`
     and `PRAGMA foreign_key_check` returns no rows (Postgres: the restore committed, and `SELECT 1` works on the new
     pool); the schema version is the app's (DATA-4); every table in `EXPECTED_TABLES` exists; every upload the
     database references exists in `uploads/`.
  6. Finish, in this order:
     1. **Commit** (part of the restore): in one database transaction on the restored data, delete the dashboard
        settings whose keys `config.yaml` now locks (CFG-7) and every row of `sessions` and, in apps with members,
        `member_sessions` (a backup has none, so this only makes sure). If this transaction fails, the restore has failed: roll back (BAK-10).
     2. **Clean up** (warnings only): delete the paths set aside in step 4. The restored data is live and checked by
        now, so a failure here does not roll back: the restore still succeeds, its report lists each path left
        behind as a warning, and a server log `warn` (source `backup`) names them. The operator deletes them by hand
        (README Troubleshooting); an app MUST NOT delete them automatically later, because after a failed rollback
        they may hold the only copy of the data.
     3. **Release the lock** (BAK-8; Postgres apps: set `control.operation` to `idle` and release the advisory
        lock, BAK-12) in a `finally`, so a failure in step 6.2 never leaves it held.
     4. **Respond** `200` with the report (counts, the dropped locked settings, warnings) and clear the caller's
        session cookie: the restored admin account replaces the current one, so the caller signs in again.

     A restore MUST report success only after step 6.1 has committed. Nothing in step 6.2 or 6.3 changes that outcome.

  The log store MUST be left untouched, and the restore itself MUST be audited (LOG-17).

  Postgres apps MUST NOT restore anything except what BAK-3's allowlist keeps: never the `logs` or `control`
  schemas, and never the `SCHEMA - public` entry (restoring it fails with "schema public already exists"). Exclusion
  flags are not a substitute: `--exclude-schema=logs` skips the objects in the schema but still runs
  `DROP SCHEMA IF EXISTS logs`, which fails the restore.
- **BAK-10** **Rollback.** If step 4, 5 or 6.1 of BAK-4 fails, the app MUST roll back before releasing the lock: SQLite
  renames the set-aside files back and reopens them; Postgres restores the pre-restore backup's dump with `pg_restore
  --clean --if-exists --single-transaction --no-owner --no-privileges --exit-on-error --use-list=<rollback list>` (BAK-4
  step 3), never with the incoming archive's list; both rename the uploads back. It then MUST run the step 5 health
  check again. If that passes, the restore request MUST return `500 internal` with the message "The restore failed and
  was rolled back. Nothing was changed.", the lock MUST return to `idle`, and a server log `error` (source `backup`)
  MUST record the cause. Sessions MUST be ended only by a successful restore.
- **BAK-11** **Failed rollback.** If the rollback itself fails, or the owner of a restore fails (BAK-12), the app
  MUST NOT serve the data:
  - It MUST move to the `restore_failed` state (BAK-8; every `/api/` request gets `503 maintenance` as in `restore`),
    write a server log `error` (source `backup`) naming the pre-restore backup file, and write the marker file
    `<dataDir>/restore-failed.json` (`{ "preRestoreBackup": "<file name or null>", "failedAt": "<ISO 8601>" }`).
    Postgres apps MUST also set `control.operation.state` to `restore_failed`, so every process moves to that state
    (BAK-12).
  - **Recovery session.** When a restore starts, the app MUST record the restoring admin's session: the SHA-256 of its
    token, the username and the session's expiry (AUTH-8). SQLite apps keep it in memory; Postgres apps store it in
    `control.operation` in the same transaction that sets `restore` (BAK-12), so it survives the owner. While the
    restore is failed, that session, and only that one, MUST be accepted despite the maintenance state, for
    `GET /api/admin/session` (which returns the recorded username), `POST /api/admin/restore`, and the snapshot routes
    `GET /api/admin/snapshots`, `GET /api/admin/snapshots/{name}` and `POST /api/admin/snapshots/{name}/restore`
    (BAK-16) only, and only until the recorded expiry; the session table restored by the failed attempt MUST NOT be
    consulted. After the expiry, recovery is by hand (README). A successful restore MUST delete the marker file, clear
    the recovery session and `pre_restore_backup`, and return to `idle`; so does every other normal end of a restore.
  - **Recovery restore.** A `POST /api/admin/restore` or `POST /api/admin/snapshots/{name}/restore` from the recovery
    session while the state is `restore_failed` (Postgres: with the marker file present) is the only operation that
    starts from that state (BAK-8). Its preview (`action=preview`) works as usual. With `action=restore` it MUST move
    `restore_failed` to `restore` (BAK-12 **Starting an operation**, step 2, with the recovery condition) and take the
    locks like any restore, so normal traffic never resumes in between, and then MUST run BAK-4 with these differences:
    - Step 3 is skipped: the live data is the half-restored data, and the original pre-restore backup stays named in
      `pre_restore_backup` and the marker file.
    - There is nothing to roll back to, so a failure in step 4, 5 or 6.1 skips BAK-10: the state returns to
      `restore_failed` with the marker file, the recovery session and its expiry unchanged, and the request gets
      `500 internal` ("The restore failed. The app stays in maintenance.").
    - On success, step 6 ends as for any restore: marker file deleted, recovery session and `pre_restore_backup`
      cleared, state `idle`, all sessions ended and the caller signed out.
    Any other session, or the recovery session after its expiry, MUST get `503 maintenance` as before. Postgres apps
    MUST admit the recovery session's requests through the activity lease by this same rule (BAK-12, **Activity lease
    and admission**).
  - **Startup.** A process MUST refuse to start (SRV-8) while the marker file exists **or** (Postgres)
    `control.operation.state` is `restore_failed`, with a message naming the pre-restore backup and the README
    section that explains how to restore it by hand. If only one of the two is present, it MUST also refuse, and the
    message names the one that is missing: the app MUST NOT clear `restore_failed` because a file is absent (the
    shared data directory may be missing or not yet mounted). Once the data is restored, the operator clears both
    explicitly: deletes the marker file and (Postgres) runs `UPDATE control.operation SET state = 'idle',
    pre_restore_backup = NULL, admin_session_hash = NULL, admin_username = NULL, admin_session_expires_at = NULL
    WHERE id = 1 AND state = 'restore_failed'`, as the README's Troubleshooting section shows.

- **BAK-5** Restore MUST NEVER write `config.yaml`. If the backup contains one, the preview MUST show a line diff
  and offer it for download; the README MUST explain how to put it in place by hand.
- **BAK-6** Postgres apps MUST run `pg_dump`/`pg_restore` as child processes, as the app role (never a superuser,
  DATA-11), with the password in the `PGPASSWORD` environment variable of the child (never on the command line), and
  the client version MUST be ≥ the server major version.

### 12.4 Automatic snapshots

An instance keeps recent backups of itself on its own disk, so a mistake, a bad upgrade or a bad restore can be
undone without the Admin having downloaded a backup first. Snapshots protect against mistakes, not against losing
the disk: the operator copies them elsewhere (README), and the server never sends them anywhere (Principle 1).

- **BAK-13** **Snapshots.** A snapshot MUST be a backup archive exactly as BAK-2 describes (database, uploads,
  `config.yaml`, the same manifest and `formatVersion`), written by the server to `storage.backupsDir` and restorable
  like any backup. Its name MUST say why it was taken:
  `agt-<app>-backup-<kind>-<ISO timestamp with : and . replaced by ->.zip`, for example
  `agt-event-calendar-backup-scheduled-2026-12-20T03-00-00-000Z.zip`.

  | Kind | Taken | Setting |
  | --- | --- | --- |
  | `scheduled` | Every `backup.auto.intervalHours` while `backup.auto.enabled` is on (BAK-14) | Kept: `backup.auto.keepScheduled` |
  | `pre-migration` | At startup, before migrations change the schema version (BAK-15) | Kept: `backup.auto.keepPreMigration` |
  | `pre-restore` | By every restore, BAK-4 step 3 | Kept: `backup.auto.keepPreRestore` |
  | `manual` | When the Admin selects **Take snapshot now** (BAK-16) | Kept: `backup.auto.keepManual` |

  - **Writing.** A snapshot MUST be taken as a backup is: it enters the `backup` state and drains (BAK-8; Postgres apps
    as the operation owner, BAK-12) and holds a consistent snapshot (BAK-9). The pre-restore snapshot is the exception:
    it runs under the restore's own lock (BAK-8). The archive MUST be written to a temporary name in `backupsDir`
    (ending in `.partial`) and renamed into place once complete, so a listed snapshot is always whole; a failure MUST
    delete the temporary file. A `.partial` file exists only while its writer holds the operation lock (BAK-8), so
    leftover ones MUST be deleted only by a process that holds it: SQLite apps at startup, before they listen; Postgres
    apps whenever they write a snapshot, as the operation owner, before writing their own. A Postgres process MUST NOT
    delete `.partial` files at startup without the operation lock.
  - **Permissions.** `backupsDir` MUST be created with mode `0700` and every snapshot with mode `0600`, because
    snapshots hold the password hashes and generated secrets that backups hold (BAK-2).
  - **Free space.** Before writing, the app MUST check the free space of `backupsDir`'s file system (`fs.statfs`). It
    needs at least `backup.auto.minFreeBytes` plus the size of the newest snapshot of any kind (or, if there is none,
    the size of the database file and `uploads/`; Postgres: the uploads only). Without it, the snapshot MUST NOT
    be written, and the app MUST NOT delete snapshots to make room.
  - **Location.** `storage.backupsDir` MUST be set only in `config.yaml` (CFG-5), never from the dashboard or an API. In
    Postgres apps every process MUST use the same `backupsDir`, as it uses the same `dataDir` (BAK-11).
- **BAK-14** **Schedule and retention.**
  - **Schedule.** A background job (BAK-8, `writesData: false`) MUST check at startup, once the server listens, and
    every 5 minutes: while `backup.auto.enabled` is on and no `scheduled` snapshot in `backupsDir` is younger than
    `backup.auto.intervalHours`, it takes one. If another backup or restore is running, or the drain does not finish
    (`409`), it tries again at the next check. Postgres apps MUST check again after taking the operation lock (BAK-12),
    so two processes never take the same scheduled snapshot.
  - **Retention.** After a snapshot is written, the app MUST delete the oldest snapshots **of the same kind** until at
    most the kind's `keep` setting remain. Only files that match BAK-13's pattern count, ordered by the timestamp in
    their names (never by the file's `mtime`); old pre-restore backups (BAK-17) are neither counted nor deleted. It MUST
    NOT delete the newest snapshot of a kind, the pre-restore backup that `restore-failed.json` or
    `control.operation.pre_restore_backup` names (BAK-11), or any file whose name does not match BAK-13's pattern; a
    Postgres pre-restore snapshot's `.list` file goes with it. Retention of `pre-restore` snapshots MUST run after the
    restore has finished (BAK-4 step 6). Lowering a `keep` setting takes effect at the next snapshot of that kind.
  - **Failures.** A scheduled snapshot that fails, or that is skipped for lack of space, MUST write a server log `error`
    (source `backup`) with the cause and, for space, the bytes needed and free. A successful one MUST write an `info`
    entry with its name and size. The app MUST record the outcome of the last attempt in memory for BAK-16's warning.
- **BAK-15** **Pre-migration snapshot.** At startup, when the database has a schema version above 0 and migrations
  are pending (DATA-4), the app MUST take a `pre-migration` snapshot **before** it runs them, whatever
  `backup.auto.enabled` says. SQLite apps take it after opening the database and before migrating; Postgres apps in
  BAK-12's **Startup** step 5, under the migration lock and as the operation owner (operation lock, `backup` state,
  write lock), before running the app migrations. If it fails, for lack of space or anything else, the app MUST refuse
  to start (SRV-8) with one line naming the cause and, for space, the bytes needed and free, and run no migration.
  There MUST be no setting that skips it: the operator frees space and starts the app again. A new, empty database takes
  no snapshot.
- **BAK-16** **Dashboard.** The **Backup & restore** tab MUST list the snapshots and their total size, and offer:

  | Route | Purpose |
  | --- | --- |
  | `GET /api/admin/snapshots` | `{ snapshots: [{ name, kind, createdAt, size }], totalBytes, schedule: { enabled, intervalHours, lastAttemptAt, lastError, warning } }`, newest first. `kind` is `scheduled`, `pre-migration`, `pre-restore` or `manual`; a pre-restore backup named as before 9.0.0 (`pre-restore-backup-<timestamp>.zip`) is listed with kind `pre-restore`. `lastError` is a reason code (`insufficient_space`, `failed`) or `null`. `warning` is true while `backup.auto.enabled` is on and the last scheduled attempt failed, or the newest `scheduled` snapshot is older than twice `backup.auto.intervalHours`; with no `scheduled` snapshot at all, only a failed attempt sets it (the job takes one at its next check) |
  | `POST /api/admin/snapshots` | Takes a `manual` snapshot: `201 { snapshot }`; `409 conflict` as a backup (BAK-8); `507 insufficient_space` when BAK-13's check fails |
  | `GET /api/admin/snapshots/{name}` | Downloads it (`audit: true`, LOG-11) |
  | `DELETE /api/admin/snapshots/{name}` | Deletes it and its `.list` file; `204`. `409 conflict` for the pre-restore backup BAK-11 names |
  | `POST /api/admin/snapshots/{name}/restore` | `action=preview|restore` (a form or JSON body): BAK-3 and BAK-4 with the snapshot as the archive, re-read and fully checked on each request, as an uploaded archive is |

  `{name}` MUST be the exact name of a file the list returns, matched against BAK-13's pattern (or the old
  pre-restore pattern) before any file is touched; anything else, and a name with a path separator, is
  `404 not_found`. These MUST be admin routes (API-11) with the CSRF header on every non-GET (SEC-5). They MUST declare
  `writesData: false` (BAK-8): a snapshot is a backup, and the restore route runs under the restore lock exactly as
  `POST /api/admin/restore` does. The tab MUST show each
  snapshot's kind, translated, its time (I18N-5) and size, **Download**, **Restore** (the preview, then a
  confirmation, FE-5), **Delete** (after a confirmation), **Take snapshot now**, and, while `warning` is true, a
  translated notice that names the cause. Deleting a snapshot is how the Admin removes content for good from the
  instance's own archives (§7.4, UPL-7).
- **BAK-17** **Upgrading from before 9.0.0.** Pre-restore backups named `pre-restore-backup-<timestamp>.zip` MUST keep
  their names. They MUST be listed (BAK-16) and can be downloaded, restored and deleted, but retention MUST NOT delete
  them; the app's upgrade notes MUST tell the operator to remove the ones they no longer need. The first scheduled
  snapshot is taken at the first check after the upgrade.

## 13. Logging

Every app keeps two logs, stored in the database and shown in the admin dashboard:

| | Server log | Audit log |
| --- | --- | --- |
| Contains | Events **not** caused by a user: startup, shutdown, migrations, scheduled jobs, configuration warnings, internal errors | Events **caused by an admin, a member or an anonymous visitor**: every state-changing request, sensitive reads, sign-ins, submissions, and rejected or denied attempts |
| Purpose | Debugging; showing warnings and errors to the admin | Accountability: who did what, when, with what outcome |
| Admin can | Filter, search, export, clear | Filter, search, export. **Never** edit or clear it |

Rule of thumb: if a request caused it, it belongs in the audit log; if the server did it by itself, it belongs in
the server log. When a user's request fails because of an internal error, both logs get an entry: the audit entry
records the outcome, the server log entry records the error. The two share the request ID.

### 13.1 Storage

- **LOG-1** Both logs MUST be stored in a **log store** separate from the app's data, so backups and restores never
  touch them (LOG-17):
  - SQLite apps: a second SQLite file, `storage.logDatabaseFile` (default `logs.sqlite`, relative to `dataDir`),
    opened with the same pragmas as the main database (DATA-5).
  - Postgres apps: a `logs` schema in the app's database.

  The log store MUST have its own numbered migrations in `server/migrations/logs/NNNN_*.sql`, listed in `LOG_MIGRATIONS`
  and run at startup like DATA-3/DATA-4. It also holds a `log_meta` key-value table (the IP-hash key and the server-log
  "seen" marker).
- **LOG-2** Log tables MUST be append-only from the application's point of view: rows MUST NOT be updated, except the
  `count`/`last_at` columns of a coalesced audit entry (LOG-11), and MUST be deleted only by retention (LOG-15) or, for
  the server log only, by the admin (LOG-20). Log tables are exempt from DATA-8.
- **LOG-3** A failure to write a log entry MUST NOT fail the request or crash the server. The app MUST report it
  once to stdout (never recursively into the server log) and carry on.
- **LOG-4** Times MUST be UTC (`at`, and `last_at` for audit entries). Every entry MUST have a UUIDv4 `id`. Both
  tables MUST be indexed on `at` and on every column the admin can filter by.

### 13.2 Server log

- **LOG-5** Apps MUST create the logger with `pino` (a direct dependency, same major version as the one Fastify uses),
  writing through `pino.multistream` to stdout **and** to a stream that inserts entries into the log store, and pass
  it to Fastify as `loggerInstance`. stdout follows `server.logLevel`. The log store MUST receive **info and above**
  (`info`, `warn`, `error`, `fatal`), whatever `server.logLevel` is. `debug` and `trace` MUST go to stdout only.
- **LOG-6** Per-request access logs ("incoming request", "request completed") MUST NOT be stored in the server log: they
  describe user activity, which the audit log covers. Apps set `disableRequestLogging: true` or filter them out of the
  log-store stream.
- **LOG-7** A server log entry MUST have: `id`, `at`, `level`, `source`, `message`, `requestId` (when the event happened
  while handling a request, e.g. a 500), and `details` (JSON). `source` MUST be a short stable name of the subsystem:
  `startup`, `shutdown`, `config`, `migrations`, `retention`, `backup`, `uploads` (UPL-3), `discord` (DSC-6),
  `fetch` (FET-6), `auth` (AUTH-2, IAM-5), `security` (SEC-4), `http` (unexpected errors while handling a request), or
  an app-specific one. Messages MUST be English.
- **LOG-8** At minimum the server log MUST record: startup (app version, schema versions, listen address, config file
  found or defaults used); configuration warnings (including the setup-password reminders of AUTH-6); every
  migration applied; each retention run that deleted entries (with counts); every unexpected error (5xx), with the
  error message and stack in `details`; failures of background work; shutdown.
- **LOG-9** SRV-6 and SEC-8 apply in full: `message` and `details` MUST NOT contain passwords, setup passwords, tokens,
  cookies, keys, database passwords or request bodies. Error details MUST contain only the error's name, message, stack
  and the route; never the request headers or body.

### 13.3 Audit log

- **LOG-10** An audit entry MUST have:

  | Field | Content |
  | --- | --- |
  | `id`, `at`, `last_at`, `count` | ID; first and last time; number of identical events (`count` is 1 unless coalesced, LOG-11) |
  | `actor_type` | `admin` (valid session), `member` (valid member session, MEM-10) or `anonymous` |
  | `actor` | Admin and member: the username (an AGT member's Traveller Name). Anonymous: an identifier the feature already collects (e.g. the submitter's Traveller Name), else null |
  | `ip_hash` | Pseudonymous client address (LOG-12). Never the raw IP |
  | `client` | `web` when the request came from the app's own UI (LOG-13), otherwise `api` |
  | `action` | The route's OpenAPI `operationId` (e.g. `createAdminEvent`, `login`, `submitEvent`) |
  | `method`, `route` | HTTP method and the route pattern (`/api/admin/events/:id`), never the full URL with query |
  | `target_type`, `target_id` | The affected resource (e.g. `event` and its UUID), when there is one |
  | `outcome` | `success` (2xx/3xx), `denied` (401, 403), `rate_limited` (429) or `failure` (any other 4xx/5xx) |
  | `status_code`, `request_id` | HTTP status; Fastify request ID, shared with any server log entry for the same request |
  | `details` | JSON summary of the change, never the full payload (LOG-14) |

- **LOG-11** **What is audited.** Apps MUST audit through one `onResponse` hook (in `server/audit.ts`), not by hand in
  each handler, so no route can be forgotten. It MUST audit:
  - every request to a non-GET `/api/` route, whatever the client and whatever the outcome; this includes
    successful and failed setup, login and logout, anonymous submissions, and every admin change;
  - GET routes marked `audit: true` (SRV-12): sensitive reads such as backup downloads and log exports;
  - every 401 or 403 response from an `/api/admin/` or `/api/member/` route, and every 429 response from any route, including GET
    routes that are otherwise not audited.

  Apart from those, ordinary reads (lists, details, health, the OpenAPI document) and unknown routes MUST NOT be
  audited. Handlers add the target and details by setting `request.audit` (`{ targetType, targetId, actor, details }`);
  the hook fills in everything else.

  **Coalescing.** Entries whose outcome is not `success` MUST be coalesced: if an entry with the same `action`,
  `outcome`, `status_code` and `ip_hash` was written in the last 60 seconds, increment its `count` and set `last_at`
  instead of inserting a new row. This keeps floods of failed logins or rate-limited requests from filling the log.
- **LOG-12** **IP pseudonymization.** `ip_hash` MUST be the first 16 hex characters of HMAC-SHA256(key, address), where
  `key` is 32 random bytes generated once and stored in `log_meta`, and `address` is `request.ip` (which honours
  `server.trustProxy`). IPv4-mapped IPv6 addresses MUST be normalized to IPv4. For IPv6, only the /64 prefix MUST be
  hashed, because clients rotate addresses inside their /64. The raw IP MUST NOT be stored or logged, in either log.
  Because the key lives in the log store, hashes stay comparable across restores.
- **LOG-13** `apiRequest()` (FE-2) MUST send `x-agt-client: web` on every request, and the hook MUST record
  `client: web` when it is present. This header is informational only: it is easy to forge, and MUST NOT affect
  authorization.
- **LOG-14** `details` MUST summarize what changed, as follows, and MUST NOT contain secrets (SEC-8) or bulk content:
  - Settings changes: each key with its old and new value.
  - Create/replace: the resource's name or title and the changed field names, not the field values (Markdown
    bodies, descriptions and file contents are never copied into the log).
  - Uploads, imports, restores: file size, detected type and the counts from the report.
  - Validation failures: the field names that failed, not the submitted values.
  - Password changes and setup: only that they happened.

### 13.4 Retention

- **LOG-15** A retention job MUST run at startup and then every hour (`setInterval(...).unref()`). It deletes entries
  older than the retention period, then, if a log still has more entries than its cap, deletes the oldest until it
  is at the cap. For the audit log, the cap MUST remove the oldest `denied`, `rate_limited` and `failure` entries first,
  and the oldest `success` entries only when there are none left. Each run that deletes anything MUST write one server
  log entry with the counts.
- **LOG-16** Retention MUST be configured with these dashboard-editable settings (CFG-6, config file wins):

  | Key | Default | Allowed |
  | --- | --- | --- |
  | `logs.serverRetentionDays` | `30` | 1–3650 |
  | `logs.serverMaxEntries` | `100000` | 1000–10000000 |
  | `logs.auditRetentionDays` | `365` | 30–3650 |
  | `logs.auditMaxEntries` | `1000000` | 10000–10000000 |

  The audit minimum of 30 days stops an admin from erasing recent audit history by shortening retention. Changing
  these settings MUST itself be audited (it is a settings change).

### 13.5 Backups

- **LOG-17** Backups MUST NOT contain either log, and restore MUST NOT change the log store. A restore MUST be audited
  like any other request, so the audit log keeps the record of the restore and of everything before it. The README
  MUST say that logs are not part of backups.

### 13.6 Admin dashboard

- **LOG-18** The dashboard MUST have two tabs, **Server log** and **Audit log** (UI-8), backed by these admin routes
  (session required; full schemas per API-10; both lists paginate per API-8, newest first):

  | Route | Purpose |
  | --- | --- |
  | `GET /api/admin/logs/server` | List with filters `level` (minimum level), `source`, `from`, `to`, `q` (text in message), `limit`, `cursor` |
  | `GET /api/admin/logs/server/export` | Same filters plus `format=jsonl\|csv`; download (`audit: true`) |
  | `GET /api/admin/logs/server/summary` | `{ unseenWarnings, unseenErrors }` since the last "seen" marker |
  | `POST /api/admin/logs/server/seen` | Sets the "seen" marker to now |
  | `DELETE /api/admin/logs/server` | Clears the server log; `204` (audited like every write) |
  | `GET /api/admin/logs/audit` | List with filters `actorType`, `action`, `outcome`, `targetType`, `targetId`, `from`, `to`, `q` (text in actor, action, target and details), `limit`, `cursor` |
  | `GET /api/admin/logs/audit/export` | Same filters plus `format=jsonl\|csv`; download (`audit: true`) |

  There MUST be no route that edits or deletes audit entries.
- **LOG-19** Both tabs MUST show a table (time in the user's time zone, plus the columns of LOG-7 or LOG-10), the
  filters above, paging, and an **Export** button that downloads the current filter as JSON Lines or CSV. Clicking an
  entry MUST show its `details`. Levels and outcomes MUST use colour and text (never colour alone):
  `error`/`fatal`/`failure` in `--agt-red`, `warn`/`denied`/`rate_limited` in `--agt-orange`. Action codes MUST be shown
  as they are (they are stable identifiers); column and filter labels MUST be translated (I18N-3).
- **LOG-20** The Server log tab MUST have a **Clear log** button that asks for confirmation. The Audit log tab MUST
  NOT have a delete or clear control.
- **LOG-21** **Error badge.** While there are unseen `warn` or higher entries, the Server log tab MUST show a badge with
  their count (`.admin-badge`; red when any are `error` or `fatal`), and the admin header MUST show a link to the tab.
  Opening the tab MUST call `POST /api/admin/logs/server/seen`. The dashboard MUST poll the summary when it loads and
  when tabs change, and MUST NOT poll in the background.
- **LOG-22** Exports MUST be generated on the server, streamed, and named
  `agt-<app>-<server|audit>-log-<timestamp>.<ext>`. CSV exports MUST neutralize spreadsheet formulas: prefix any cell
  that starts with `=`, `+`, `-`, `@`, tab or carriage return with a single quote.

### 13.7 Privacy

- **LOG-23** The README MUST document what both logs contain: the audit log holds pseudonymous IP hashes, admin
  usernames, member usernames (an AGT member's Traveller Name) and identifiers that anonymous features collect, for
  `logs.auditRetentionDays`. Apps with AGT sign-in MUST also list what they store about AGT members (IAM-7). Public
  forms that write to the audit log SHOULD say, in one translated sentence, that submissions are logged with a
  pseudonymous network identifier for abuse prevention.

## 14. Frontend architecture

- **FE-1** Apps MUST have two Vite entries: `index.html` (public UI, `src/main.tsx`) and `admin.html` (admin dashboard,
  `src/admin/main.tsx`, `<meta name="robots" content="noindex">`), plus `embed.html` in an app with an embed (EMB-1).
  All MUST set `lang`, the viewport meta, the AGT logo favicon and two theme colours,
  `<meta name="theme-color" content="#f7f3ee" media="(prefers-color-scheme: light)">` and
  `<meta name="theme-color" content="#0a0a0a" media="(prefers-color-scheme: dark)">`. `index.html` and `admin.html` MUST
  load `/theme.js` first (UI-2), and so MUST `embed.html` (EMB-1). The admin bundle MUST NOT be imported by the public
  or the embed entry.
- **FE-2** All API calls MUST go through `src/lib/client.ts`:
  - `apiRequest<T>(path, { method?, json?, formData?, signal? })` sends `json` as a JSON body or `formData` as a
    multipart body, and returns the parsed JSON response (`undefined` for `204`);
  - `apiFetch(path, options)` takes the same options and returns the `Response`, for downloads;
  - both MUST be same-origin, use `cache: 'no-store'` and `credentials: 'same-origin'`, add the CSRF header to every
    non-GET request and `x-agt-client: web` to every request (LOG-13), retry `503 maintenance` as FE-5 says, and throw
    `ApiError` for any other non-2xx answer: an `Error` with `readonly status`, `error` (the code), `message`,
    `fields` and `params` from the error body (API-6).

  API types MUST live in `src/lib/api.ts`.
- **FE-3** Server data MUST NOT be persisted on the client (no service workers, no IndexedDB/localStorage
  caches of API data). `localStorage` MUST hold only user preferences and user-owned lists (e.g. bookmarks) under
  `agt_<app_snake>_*` keys, which MUST be read defensively (invalid JSON → defaults).
- **FE-4** Deep links MUST use query parameters on `/` (e.g. `?event_id=<uuid>`), not paths, and MUST be rewritten
  with `history.replaceState` when normalized.
- **FE-5** Every load and mutation MUST have visible loading, success and error states. Errors MUST show the translated
  text of the `error` code and of each field `code`, next to their fields (I18N-6); the server's English `message` is
  only the fallback for unknown codes. Long operations (import, restore) MUST show a preview first and require an
  explicit confirm. `503 maintenance` MUST be shown as a non-blocking notice and retried once after `Retry-After`
  (BAK-8).
- **FE-6** Forms MUST validate with the same `src/lib/validation.ts` functions the server uses, so field codes and
  messages match (I18N-6). The server remains the authority.
- **FE-7** Icons MUST be inline React SVG components in `src/components/Icons.tsx` (`aria-hidden="true"`), never
  an icon font or external sprite.
- **FE-8** Framework-free logic (date math, filtering, parsing, validation, settings) MUST live in `src/lib/`
  with unit tests; components SHOULD stay thin.

## 15. Visual design system

The AGT look is high-contrast orange with red accents, matching the AGT brand: on black in the dark theme, on
off-white in the light theme (UI-2). All AGT apps MUST look like one family.

### 15.1 Tokens

- **UI-1** These tokens are defined by the AGT base stylesheet (UI-16), which apps MUST import unchanged; the block
  below is a copy of its `:root` rule for reference. The admin entry MUST import `src/styles.css` (and with it the base
  stylesheet) before `src/admin/admin.css`. Component CSS MUST use tokens (`var(--…)`) instead of raw colours, except
  `#fff` for text on `--agt-red-orange` (A11Y-1), so every colour follows the theme (UI-2):
  - a translucent tint of a token MUST be `color-mix(in srgb, var(--token) N%, transparent)`;
  - a colour no token gives (a shadow, an overlay, a gradient) MUST be a `light-dark(<light>, <dark>)` pair, or one
    value that suits both themes; a text or border colour among them MUST meet A11Y-1 in both themes;
  - a colour that comes from data (e.g. a tag colour a Moderator picks) MUST NOT be a text colour. It MAY be a swatch,
    a border or a background tint of at most 15% (`color-mix(in srgb, <colour> 15%, transparent)`) beside or behind
    text in `--text`, and MUST NOT be the only way to convey a meaning (WCAG 1.4.1);
  - new tokens MUST be added to this spec first.

  ```css
  :root {
    color-scheme: light dark;
    font-family: 'NMS Futura', Inter, ui-sans-serif, system-ui, sans-serif;
    color: var(--agt-orange);
    background: var(--bg);
    font-synthesis: none;
    text-rendering: optimizeLegibility;
    /* Every colour that differs is light-dark(<light theme>, <dark theme>); color-scheme picks one (UI-2). */
    --agt-orange: light-dark(#9c4500, #ffb451);      /* primary text accent, links, focus ring */
    --agt-red-orange: #cb4c2b;                       /* primary buttons, scrollbar; white text on it is 4.56:1 */
    --agt-red: light-dark(#d10400, #ff0500);         /* borders of primary/selected elements, danger */
    --bg: light-dark(#f7f3ee, #0a0a0a);              /* page background */
    --surface: light-dark(#fffdf9, #111111);         /* panels, cards */
    --surface-raised: light-dark(#efe9e1, #161616);  /* headers, buttons, inputs */
    --surface-soft: light-dark(#e8e1d7, #1a1a1a);    /* hover / nested surfaces */
    --heading: light-dark(#0c0a09, #fff);            /* headings, field values, emphasized text (UI-4) */
    --text: light-dark(#1c1917, #f7f3ee);            /* body text */
    --muted: light-dark(#5f574e, #a39c93);           /* secondary text, help text */
    --label: light-dark(#8a3d00, rgba(255, 180, 81, 0.72)); /* field labels */
    --danger-text: light-dark(#b3261e, #ff6b5e);     /* field errors, danger notices */
    --error-text: light-dark(#b3261e, #ff8b86);      /* error notes */
    --success-text: light-dark(#1d6b43, #7bdba8);    /* success notes */
    --notice-text: light-dark(#7a5200, #ffcc66);     /* admin notices */
    --footer-bg: #ffb451;                            /* the footer bar, in both themes (UI-18) */
    --footer-text: #050505;                          /* text on --footer-bg: 11.55:1 */
    --line: light-dark(rgba(209, 4, 0, 0.25), rgba(255, 5, 0, 0.22));        /* default borders */
    --line-strong: light-dark(rgba(209, 4, 0, 0.65), rgba(255, 5, 0, 0.55)); /* emphasized and button borders */
    --radius-sm: 0.55rem;       /* buttons, inputs */
    --radius: 0.85rem;          /* panels, cards */
    --radius-lg: 1.15rem;       /* modals */
    --shadow: 0 24px 70px light-dark(rgba(0, 0, 0, 0.12), rgba(0, 0, 0, 0.42));
  }
  ```

- **UI-2** **Themes.** Every app MUST offer three themes, and the base stylesheet (UI-16) draws both palettes:

  | Choice | `theme` value | What the page shows |
  | --- | --- | --- |
  | **Automatic** (default) | `auto` | The light or dark theme, as the browser's `prefers-color-scheme` says |
  | **Dark** | `dark` | The dark theme: the UI-1 tokens' second values |
  | **Light** | `light` | The light theme: the UI-1 tokens' first values, with the same layout, fonts and components |

  - **How it works.** Every themed colour is a `light-dark()` pair, and `:root` has `color-scheme: light dark`, so
    with no `data-theme` on `<html>`, or `data-theme="auto"`, the browser picks the theme. `data-theme="dark"` or
    `"light"` fixes it. Apps MUST switch themes only through `data-theme`, and MUST NOT define a palette of their
    own (UI-1, UI-16).
  - **Stored choice.** The choice MUST be stored as `theme` (`"auto"`, `"dark"` or `"light"`, exactly) in the app's
    settings object (I18N-4), never on the server. A missing or invalid value means `auto` (FE-3). The public UI and
    the admin dashboard share it.
  - **No flash.** Every app MUST copy `assets/js/theme.js` unmodified to `public/theme.js` (UI-15) and load it as
    the first `<script>` in the `<head>` of `index.html` and `admin.html`, before any stylesheet, with its settings
    key and without `async`, `defer` or `type="module"`:

    ```html
    <script src="/theme.js" data-settings-key="agt_<app_snake>_settings"></script>
    ```

    It sets `data-theme` from the stored choice before the first paint. Apps MUST NOT inline it (SEC-1).
  - **Changing it.** When the user picks a theme (I18N-4) or imports one (PRF-4), the app MUST set `data-theme` on
    `<html>` at once, without a reload.
  - **Embeds** take the theme from their `theme` option, never from storage: `embed.html` loads `/theme.js` first
    too, with `data-query-option` instead of `data-settings-key` (EMB-1).

### 15.2 Typography and assets

- **UI-3** Apps MUST bundle fonts in `public/` and declare them with `@font-face` (`font-display: swap`):
  `NMS Futura` (`/NMSFuturaProBook_Kerned.ttf`) for UI text; a monospace stack
  (`ui-monospace, SFMono-Regular, Menlo, monospace`) for data, codes, timestamps and labels in tables;
  `Twemoji Country Flags` (`/fonts/TwemojiCountryFlags.woff2`, `unicode-range: U+1F1E6-1F1FF`, keep its
  CC BY 4.0 licence file) wherever flags are shown; `NMS Glyphs Mono` for portal codes (UI-14). The fallback
  stack MUST render Thai, Chinese, Hindi and Japanese (system fonts), because NMS Futura does not cover them.
  The community `NMS Alphabet` font (Expedition alphabet, FontStruct) is not an AGT asset: its licence prohibits
  hosting it as a web font, so apps MUST NOT bundle it.
- **UI-14** Portal codes MUST be displayed as No Man's Sky portal glyphs using the bundled **NMS Glyphs Mono**
  typeface, copied from the spec repository's `assets/fonts/` (UI-15) to `public/NMS-Glyphs-Mono-fixed2026.ttf` (internal
  family name `NMS Glyphs`, style `Glyphs-Mono`). The font maps only the characters `0–9` and uppercase
  `A–F`, one glyph per hexadecimal digit. Rules:
  - It MUST be declared once and used only through the `.portal-glyphs` class, never as a general text font:

    ```css
    @font-face {
      font-family: 'NMS Glyphs Mono';
      src: url('/NMS-Glyphs-Mono-fixed2026.ttf') format('truetype');
      font-display: block; /* never flash the hex digits in a fallback font as if they were glyphs */
    }

    .portal-glyphs {
      font-family: 'NMS Glyphs Mono';
      font-size: 1.5em;
      line-height: 1;
      letter-spacing: 0.08em;
      font-variant-ligatures: none;
      white-space: nowrap;
    }
    ```

  - Glyphs MUST be rendered only for a valid code: exactly 12 hexadecimal digits after trimming and uppercasing
    (check with a shared `isPortalCode()` in `src/lib/`). The code MUST be uppercased before rendering, because the
    font has no lowercase characters. Anything else (placeholders such as `TBA`, legacy values) MUST be shown as
    plain text in the monospace stack, never in the glyph font.
  - The hexadecimal code MUST always be shown as text as well (`.portal-code-value`, monospace stack) next to the
    glyphs. The glyph element MUST be `aria-hidden="true"` and `translate="no"`, so screen readers and translation
    tools get the hex text. Copy buttons, share links and exports MUST use the hex text.
  - Glyphs inherit the text colour (`--agt-orange` by default); individual glyphs MUST NOT be recoloured.
  - Forms that accept a portal code MUST take hex input in a normal text field and MAY show a live glyph preview
    using the same class.
- **UI-4** Headings and button labels MUST be uppercase with wide letter spacing (`0.12em`) and heavy weight;
  body text MUST be sentence case. Headings MUST use `--heading`, body text `--text` and secondary text `--muted`.
- **UI-5** Apps MUST use the official logo `public/AgtOfficialLogo.webp` as the favicon and in the header brand lockup
  (decorative: `alt=""` and `aria-hidden="true"` next to visible brand text). Brand assets MUST be copied from the spec
  repository's `assets/` (UI-15), never hotlinked.
- **UI-15** **Asset sources and licences.** The logo and fonts named in UI-3, UI-5 and UI-14, the base stylesheet
  (UI-16) and the theme loader (UI-2), come from
  [`assets/`](https://github.com/agtdarkshadow04/agt_webapp_specification/blob/v9.0.0/assets/README.md) in the spec's
  source repository, at the tag of the spec version the app follows. Apps MUST copy them unmodified, under the same file
  names, and check each file against the SHA-256 in `assets/README.md`. The fonts' licences make the next two points
  conditions of redistribution, so they are requirements:
  - **Licence files.** Apps MUST ship, unmodified, `public/fonts/NMSFuturaProBook-OFL.txt` (OFL 1.1 requires the
    licence to travel with the font) and, if they bundle the flag font, `public/fonts/TwemojiCountryFlags-LICENSE.md`
    (MIT notice and CC BY 4.0 attribution), copied from `assets/licenses/` and checked against their SHA-256. They
    are served and included in the Docker image like every other file in `public/`.
  - **Credits.** The README MUST have a **Credits** section (DOC-1) with one entry per bundled font, giving its
    name, everyone in its **Credit** column in `assets/README.md` (for the two No Man's Sky fonts, NMS Futura and NMS
    Glyphs Mono, their embedded authors and Hello Games), its licence with a link to the licence (or to the shipped
    licence file), and its source link. For NMS Glyphs Mono (CC BY-NC-SA 4.0), the entry also states that the font
    is used unmodified and only non-commercially. The base stylesheet, the theme loader and the logo need no entry.

  No modification notice is needed, because apps MUST NOT modify the assets. The licences themselves apply whatever
  this spec says:
  the AGT logo is © Alliance of Galactic Travellers with all rights reserved and is used only in AGT apps, and
  NMS Glyphs Mono is CC BY-NC-SA 4.0, so an app that shows portal glyphs is non-commercial.

### 15.3 Page chrome

- **UI-6** Apps MUST set `html, body { min-width: 300px }`. The body background is `--bg` with two subtle radial
  gradients and a faint 40 px grid overlay (`body::before`, fading out towards the bottom), as defined in the base
  stylesheet (UI-16).
- **UI-7** The public layout MUST be a `site-header` with the brand lockup (logo, "Alliance of Galactic Travellers"
  brand name, product name) on the left and the header buttons of UI-17 on the right, then
  `<main id="main-content">`, then the `site-footer` of UI-18. The brand lockup MUST link to the app's home view.
- **UI-8** The admin layout MUST be `admin-shell` → `admin-header` (title, signed-in username, "View site" link, Sign
  out) → `admin-main` (max width 80 rem) → `admin-tabs` (a `role="tablist"` row of `.button`s;
  `aria-selected="true"` gets `--agt-red` border and a translucent red background; counts in `.admin-badge`)
  → one `admin-panel` per tab (`--surface`, `--line` border, `--radius`). The standard tabs MUST come in this order:
  resource tabs (a fetched list's tab among them, FET-6), **Moderation queue** (if anonymous writes), **Images**
  (if uploads, UPL-4), **Members** (if members, MEM-7), **Discord** (if Discord webhooks and the app gives them a
  tab, DSC-5), **Settings**, **Server log**, **Audit log**
  ([§13.6](#136-admin-dashboard)), **Backup & restore**, **Account** (change password). Import/migration tabs, if
  any, MUST go before Backup & restore.

### 15.4 Components

- **UI-9** Apps MUST use these classes from the base stylesheet (UI-16) and MUST NOT restyle or reinvent them:

  | Class | Use |
  | --- | --- |
  | `.button` | Default button: `--surface-raised`, `--line-strong` border, `--radius-sm`, orange uppercase 0.65 rem bold text, min-height 2.45 rem |
  | `.button-primary` | One per view: white text on `--agt-red-orange`, `--agt-red` border |
  | `.button-secondary`, `.button-icon` | Secondary actions; square icon-only buttons (need `aria-label`) |
  | `.field` (`> span` label, input/select/textarea), `.field-help`, `.field-error`, `[aria-invalid='true']` | Form fields |
  | `.modal-backdrop`, `.modal-header`, `.modal-close`, `.modal-scroll-region`, `.modal-toast` | Dialogs |
  | `.error-note`, `.success-note`, `.admin-notice` (`.danger`) | Inline status messages |
  | `.sr-only` | Visually hidden text |

- **UI-10** Focus MUST be `outline: 2px solid var(--agt-orange); outline-offset: 3px` on `:focus-visible` for all
  interactive elements, except in the footer, whose focus UI-18 sets. Outlines MUST NOT be removed without this
  replacement. Selection colour: near-black (`#050505`) in the dark theme and white in the light theme, on
  `--agt-orange`, except in the footer (`--footer-bg` on `--footer-text`, UI-18). Scrollbars: thin, `--agt-red-orange`
  thumb.
- **UI-11** Transitions MUST be 0.15 s ease on colour, background, border, transform and shadow, except the header
  button icons, whose transitions UI-17 sets, and the footer's slide, which UI-18 sets. The base stylesheet (UI-16)
  disables all animation and transitions under `@media (prefers-reduced-motion: reduce)`; app CSS MUST keep its own
  animations within that override.
- **UI-16** **Base stylesheet.** The normative CSS is the file `assets/css/agt-base.css` in the spec's source
  repository, at the tag of the spec version the app follows. It contains the UI-1 tokens with both themes' values, the
  UI-2 `data-theme` rules, the UI-3 and UI-14 `@font-face` rules, the UI-6 page background, the UI-9 components, the
  UI-10 focus, selection and scrollbar styles, the UI-11 reduced-motion override, the UI-17 header buttons, the UI-18
  footer and the `.portal-glyphs` class. Apps MUST:
  - copy it unmodified to `src/agt-base.css` (its SHA-256 is listed in `assets/README.md`, UI-15);
  - import it first, with `@import './agt-base.css';` as the first rule of `src/styles.css`;
  - put app-specific rules after it, never edit it, never redefine its tokens, and never override its rules for
    the UI-9 classes (add a modifier class for a variant instead).

  A change to the base stylesheet is a spec change (SPEC-4); apps pick it up when they move to the new spec
  version.
- **UI-17** **Header buttons.** Every public UI MUST end its `site-header` with exactly these buttons, built and
  styled as this rule says, so they look and behave the same in every AGT app:
  - **Placement and order.** One `<div class="header-actions">`, the last child of the header and right-aligned
    (the base stylesheet's `.header-actions`). Inside it, an app's own header buttons come first, in any order the
    app chooses, then the standard buttons, always last and in this order:
    1. **Account** (apps with members, MEM-8);
    2. **Bug report**;
    3. **Settings**.

    Nothing goes between or after the standard buttons. Apps without members have only Bug report and Settings.
  - **Markup and classes.** Every header button, the app's own included, has the class `header-button` and one
    icon with the class `header-button-icon`; the standard buttons add their own class:

    | Button | Element and class | Content | Accessible name and `title` (translated, I18N-3) | Action |
    | --- | --- | --- | --- | --- |
    | Account, signed out | `<a class="header-button account-button">` to the sign-in page, or a `<button>` with that class that opens a sign-in dialog | `UserIcon` | `aria-label` and `title` "Sign in" | Opens the sign-in page (MEM-8) |
    | Account, signed in | `<button type="button" class="header-button account-button">` | `UserIcon`, then `<span class="account-button-text">` with `<span class="account-button-name">` (the display name or username) and `<span class="account-button-role">` (the translated role), then `<span class="sr-only">` "Account" | **No `aria-label`:** the name comes from the content, "{name} {role} Account", so it starts with the visible text (WCAG 2.5.3, A11Y-1). `title` "Account: {name}, {role}" | Opens the account dialog or menu (MEM-8) |
    | Bug report | `<a class="header-button bug-link" href="{site.supportUrl}" target="_blank" rel="noopener noreferrer">` | `BugIcon` | `aria-label` and `title` "Report a bug or get support" | Opens `site.supportUrl` in a new tab (SEC-13); always shown, since the setting has a default |
    | Settings | `<button type="button" class="header-button settings-button">` | `SettingsIcon` | `aria-label` and `title` "Settings" | Opens the user settings dialog (I18N-4) |

    A button that opens a dialog MUST have `aria-haspopup="dialog"`, `aria-expanded` and `aria-controls` naming the
    dialog. Icons MUST NOT have a visible text label, except the account button's name and role. An app's own
    header buttons MUST be icon-only `header-button`s with an `aria-label` and a `title`.
  - **Icons.** Inline SVG components in `src/components/Icons.tsx` (FE-7): `<svg class="icon header-button-icon"
    viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"
    stroke-linejoin="round" aria-hidden="true" focusable="false">` with exactly these children:
    - `UserIcon`: `<circle cx="12" cy="8" r="4" />`, `<path d="M4 21a8 8 0 0 1 16 0" />`
    - `BugIcon`: `<path d="M12 20v-9" />`, `<path d="M14 7a4 4 0 0 1 4 4v3a6 6 0 0 1-12 0v-3a4 4 0 0 1 4-4z" />`,
      `<path d="M14.12 3.88 16 2" />`, `<path d="M21 21a4 4 0 0 0-3.81-4" />`,
      `<path d="M21 5a4 4 0 0 1-3.55 3.97" />`, `<path d="M22 13h-4" />`, `<path d="M3 21a4 4 0 0 1 3.81-4" />`,
      `<path d="M3 5a4 4 0 0 0 3.55 3.97" />`, `<path d="M6 13H2" />`, `<path d="m8 2 1.88 1.88" />`,
      `<path d="M9 7.13V6a3 3 0 1 1 6 0v1.13" />`
    - `SettingsIcon`: `<path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.09a2 2 0 0 1 1 1.74v.5a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.38a2 2 0 0 0-.73-2.73l-.15-.09a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z" />`,
      `<circle cx="12" cy="12" r="3" />`
  - **Appearance and behaviour.** The base stylesheet (UI-16) defines them, every rule scoped under
    `.header-actions` so it outranks an app's generic rules (an `.icon` size, a `.site-header a` colour). Apps MUST NOT
    restyle `.header-actions`, `.header-button`, `.header-button-icon`, `.account-button`, `.account-button-text`,
    `.account-button-name`, `.account-button-role`, `.bug-link` or `.settings-button`, nor give the header buttons
    another look:
    - no border and no background; icons in `--agt-red`, 1.25 rem square (1.2 rem at 760 px and below); 1.2 rem
      between buttons (0.8 rem at 760 px and below, where the row may wrap);
    - the account button's name in `--heading`, 0.72 rem bold, cut with an ellipsis at 11 rem; its role below it in
      `--muted`, 0.6 rem uppercase; at 760 px and below the name and role are visually hidden (as `.sr-only`) but
      stay in the accessible name;
    - **hover and press:** every header button's icon turns a full circle and grows to 1.15× on hover
      (`rotate(360deg) scale(1.15)`) and turns again and shrinks to 0.9× while pressed (`rotate(720deg) scale(0.9)`),
      over 0.45 s with `cubic-bezier(0.34, 1.56, 0.64, 1)`; the **account** icon only grows to 1.15×, without
      turning; the **settings** icon turns half a circle on hover (`rotate(180deg) scale(1.15)`) and, while pressed,
      turns back to a quarter turn anticlockwise of rest (`rotate(-90deg) scale(0.9)`), over 0.3 s `ease`;
    - focus is the UI-10 outline; under `prefers-reduced-motion: reduce` the base stylesheet's override (UI-11)
      stops the motion.
  - **Tests.** The browser tests (TEST-6) MUST check the order of the standard buttons, that each has its accessible
    name, and that the header icons are 1.25 rem (1.2 rem at 760 px and below), at every UI-12 width.
- **UI-18** **Footer.** Every public UI MUST end with exactly this footer, so it looks and behaves the same in every
  AGT app. The admin dashboard (UI-8) and the embed (EMB-1) MUST NOT have one.
  - **The standard links.** The footer MUST start with these ten links, in this order, each opening in a new tab
    (`target="_blank"`, `rel="noopener noreferrer"`, SEC-13), with its label translated in every locale (I18N-3)
    except **AGT NAVI**, a name that stays as it is (`COMMON_TRANSLATIONS`):

    | # | Label | Address |
    | --- | --- | --- |
    | 1 | Home | `https://www.nms-agt.com/` |
    | 2 | About | `https://www.nms-agt.com/about-the-agt` |
    | 3 | Team | `https://www.nms-agt.com/team` |
    | 4 | Contribute | `https://www.nms-agt.com/contribute` |
    | 5 | Galactic Archives | `https://www.nms-agt.com/agt-galactic-archives` |
    | 6 | Engage | `https://www.nms-agt.com/engage` |
    | 7 | AGT NAVI | `https://www.nms-agt.com/agt-navi` |
    | 8 | Terms | `https://www.nms-agt.com/terms` |
    | 9 | Support | `site.supportUrl` (CFG-5), as the header's Bug report button (UI-17) |
    | 10 | Copyright | `https://www.nms-agt.com/terms/copyright` |

  - **The app's own links** (MAY) come after the tenth, in the same row with the same separators: links (an app's
    own page or feed MAY open in the same tab) or `<button type="button" class="footer-link-button">`s, which look
    like the links; a button that opens a dialog follows A11Y-2. Nothing goes before the standard links.
  - **The app's own text** (MAY): at most one `<p class="footer-note">` between the links and the copyright line,
    e.g. a licence notice with its source code link, or a line naming the app's group.
  - **The copyright line** MUST come last: `© {year} Alliance of Galactic Travellers`, one translated string with a
    `{{year}}` placeholder, filled with the browser's current year.
  - **Markup.** Exactly this structure, with every string translated (I18N-3):

    ```html
    <footer class="site-footer">
      <div class="footer-panel">                     <!-- "footer-panel is-open" while open -->
        <button type="button" class="footer-toggle" aria-expanded="false" aria-controls="site-footer-body"
          title="Show the AGT links"><span>AGT Links</span><ChevronUpIcon /></button>
        <div class="footer-body" id="site-footer-body" inert>   <!-- no inert while open -->
          <nav class="footer-links" aria-label="Footer links">
            <a href="https://www.nms-agt.com/" target="_blank" rel="noopener noreferrer">Home</a>
            <span class="footer-separator" aria-hidden="true">|</span>
            <!-- … the other nine standard links, then the app's own, each after a separator -->
          </nav>
          <p class="footer-note">…</p>               <!-- optional -->
          <p class="footer-copyright">© 2026 Alliance of Galactic Travellers</p>
        </div>
      </div>
    </footer>
    ```

  - **Collapsed and open.** The footer MUST start collapsed on every page view, and the state MUST NOT be stored.
    - **Collapsed:** only the tab shows, centred on the bottom edge of the window; the body is below it, and has
      `inert`, so its links are out of the tab order and screen readers skip them. The tab reads **AGT Links** with
      `ChevronUpIcon`, `title` **Show the AGT links**, `aria-expanded="false"`.
    - **Open:** opening MUST add `is-open` to `.footer-panel` and remove `inert`, and the body slides up. The tab
      reads **Close** with `ChevronDownIcon`, `title` **Hide the AGT links**, `aria-expanded="true"`.
    - **Escape** MUST close the open footer and move focus to the tab, except while a dialog is open: then Escape
      MUST close only the dialog, the footer stays open, and focus returns to the dialog's opener (A11Y-2).
    - **Focus leaving it:** when focus lands on an element outside the footer and outside any open dialog, the footer
      MUST close without moving focus, so an open footer never hides the focused element (WCAG 2.4.11). This applies
      however the footer was opened (keyboard or pointer), and to focus moved by script. Opening the footer never closes
      it by itself. A dialog opened from the footer (a `footer-link-button`) leaves it open, so its opener never becomes
      `inert`.
    - The tab's label is visible text, so the tab MUST NOT have an `aria-label`.
  - **Icons.** `ChevronUpIcon` and `ChevronDownIcon` in `src/components/Icons.tsx` (FE-7): `<svg class="icon
    footer-toggle-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
    stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">` with exactly
    `<path d="m18 15-6-6-6 6" />` (up) or `<path d="m6 9 6 6 6-6" />` (down).
  - **Appearance and behaviour.** The base stylesheet (UI-16) defines them, every rule scoped under `.site-footer`.
    Apps MUST NOT restyle `.site-footer`, `.footer-panel`, `.footer-toggle`, `.footer-toggle-icon`, `.footer-body`,
    `.footer-links`, `.footer-link-button`, `.footer-separator`, `.footer-note` or `.footer-copyright`, nor give the
    footer another look:
    - `.footer-panel` is fixed to the bottom of the window across its width, below dialogs (`z-index` 100, under
      `.modal-backdrop`), and slides between `translateY(100%)` and none over 0.3 s `ease-in-out` (no motion under
      `prefers-reduced-motion: reduce`, UI-11);
    - the in-flow `.site-footer` keeps a 2.5 rem space at the end of the page, so the tab never covers the last
      content, at every width and font scale; it MUST stay the last element of the page's layout (UI-7);
    - `--footer-text` on `--footer-bg` (bright orange in both themes, 11.55:1, A11Y-1), `--line-strong` top
      borders; bold uppercase links with `0.12em` spacing, underlined on hover, at least 1.5 rem tall (WCAG 2.5.8);
    - focus is the UI-10 outline in `--footer-text`, drawn inside the tab (`outline-offset: -4px`) so it never falls
      on the page behind it; selected text is `--footer-bg` on `--footer-text`, since UI-10's selection colours are
      the footer's own in the dark theme;
    - the slide is 0.3 s `ease-in-out`, the exception to UI-11's 0.15 s.
  - **Tests.** The browser tests (TEST-6) MUST check the order and addresses of the ten standard links, the tab's
    `aria-expanded`, `title` and label in both states, that no footer link is focusable while collapsed, that Escape
    closes the footer and focuses the tab, that, however the footer was opened, moving focus to the page (e.g. Shift+Tab
    from the tab, or a script's `focus()`) closes it and leaves focus on that element, that a dialog opened from a
    `footer-link-button` closes on Escape with the footer still open and focus on the button, and that the last element
    of `<main>` can be scrolled clear of the tab, at every UI-12 width and at 300 px with the 2× font scale.
- **UI-12** Responsive breakpoints: `1180px`, `760px`, `520px` (public) and `640px` (forms/admin). Layouts
  MUST work from 300 px wide without horizontal page scrolling; wide tables scroll inside their container.
- **UI-13** Media MUST NOT auto-play with sound. Any ambient audio (like the AGT anthem) MUST be off until
  the user turns it on, and the choice MUST be stored in user settings.

## 16. Accessibility

- **A11Y-1** Apps MUST meet WCAG 2.2 AA in both themes (UI-2). Text contrast MUST be ≥ 4.5:1. Text MUST use only
  these token pairs, and any new pair MUST be checked with the WCAG 2.x formula in both themes before it is used (UI
  controls and borders need ≥ 3:1). Each cell gives the dark theme, then the light theme:

  | Text | on `--bg` | on `--surface` | on `--surface-raised` | on `--surface-soft` |
  | --- | --- | --- | --- | --- |
  | `--heading` | 19.80 / 17.88 | 18.88 / 19.45 | 18.10 / 16.38 | 17.40 / 15.22 |
  | `--text` | 17.92 / 15.83 | 17.09 / 17.21 | 16.38 / 14.50 | 15.75 / 13.48 |
  | `--agt-orange` | 11.22 / 5.82 | 10.70 / 6.33 | 10.25 / 5.33 | 9.86 / 4.96 |
  | `--muted` | 7.29 / 6.42 | 6.95 / 6.98 | 6.66 / 5.88 | 6.41 / 5.47 |
  | `--label` | 6.09 / 6.92 | 5.95 / 7.52 | 5.85 / 6.34 | 5.70 / 5.89 |
  | `--danger-text` | 7.09 / 5.92 | 6.76 / 6.43 | 6.48 / 5.42 | 6.23 / 5.04 |
  | `--error-text` | 8.76 / 5.92 | 8.35 / 6.43 | 8.00 / 5.42 | 7.70 / 5.04 |
  | `--success-text` | 11.82 / 5.87 | 11.28 / 6.39 | 10.81 / 5.38 | 10.39 / 5.00 |
  | `--notice-text` | 13.28 / 6.26 | 12.66 / 6.81 | 12.13 / 5.74 | 11.67 / 5.33 |
  | `--agt-red` | 4.97 / 5.10 | 4.74 / 5.54 | 4.54 / 4.67 | 4.37 / 4.34: **not for text** |

  White text on `--agt-red-orange` (`.button-primary`) is 4.56:1 in both themes, and `--footer-text` on `--footer-bg`
  (UI-18) is 11.55:1. `--agt-red` text MUST NOT be put on `--surface-soft` (hover and nested surfaces); use `--text`
  with a red border or icon there instead.
- **A11Y-2** Dialogs MUST use the shared `useDialog(dialogRef, initialFocusRef, onClose)` hook: Escape closes,
  Tab is trapped, initial focus is set, focus returns to the opener, page scroll is locked. Dialogs MUST have
  `role="dialog"`, `aria-modal="true"` and `aria-labelledby`. Openers MUST set `aria-haspopup="dialog"` and
  `aria-expanded`.
- **A11Y-3** Every icon-only button MUST have a translated `aria-label` (and matching `title`). Decorative images
  and icons MUST be `aria-hidden="true"`.
- **A11Y-4** Status changes (loading, saved, errors, connection state) MUST be announced with `role="status"` /
  `aria-live="polite"`; blocking errors MUST use `role="alert"`.
- **A11Y-5** Every input MUST have a visible label; errors MUST be linked with `aria-invalid` and
  `aria-describedby`. Everything MUST be operable by keyboard alone.
- **A11Y-6** Apps MUST provide a user-selectable font scale (1×–2×) in user settings and size text in `rem`.

## 17. Internationalization

- **I18N-1** Every app MUST ship all AGT locales, in this order (`value`, label, flag):

  | Code | Label | Flag |
  | --- | --- | --- |
  | `en` | English | 🇬🇧 |
  | `fr` | Français (French) | 🇫🇷 |
  | `de` | Deutsch (German) | 🇩🇪 |
  | `es` | Español (Spanish) | 🇪🇸 |
  | `pt` | Português (Portuguese (Brazilian)) | 🇧🇷 |
  | `it` | Italiano (Italian) | 🇮🇹 |
  | `th` | ไทย (Thai) | 🇹🇭 |
  | `zh` | 中文 (Mandarin Chinese) | 🇨🇳 |
  | `hi` | हिन्दी (Hindi) | 🇮🇳 |
  | `ja` | 日本語 (Japanese) | 🇯🇵 |

  `Code` is the value stored in preferences and used as a key; it is a BCP 47 language tag. Where the region matters,
  apps MUST use the full BCP 47 tag for `<html lang>`, `Intl` formatters and the `hreflang` of links: `pt-BR` for `pt`.
  Every other code is its own tag. Changing a stored code would reset visitors' saved preferences, so codes MUST NOT be
  renamed. A new locale MUST be added to this table first, then to every app.
- **I18N-2** Public strings MUST live in `src/translations.ts`: `export const LOCALES`, `type Locale`,
  `type Translations`, one object per locale, `TRANSLATIONS: Record<Locale, Translations>`,
  `getTranslations(locale)` (falls back to English) and `formatTranslation(template, values)` with
  `{{name}}` placeholders. Admin strings MUST live in `src/admin/i18n.ts` with `getAdminTranslations(locale)`.
  Brand and product names that are never translated MUST go in a `COMMON_TRANSLATIONS` object. Components MUST read
  strings through `useI18n()` from `src/components/I18n.tsx`, whose `I18nProvider` wraps each entry's root and gives
  `locale`, `t` (the string table), `error()` (I18N-6) and the formatters of I18N-5; admin components through
  `useAdminI18n()` from `src/admin/context.ts`, which gives the same with the admin table.
- **I18N-3** Components MUST NOT contain hard-coded user-visible text (including `aria-label`, `title`,
  placeholders and `alt`). Tests (`src/lib/translations.test.ts`, `src/lib/adminTranslations.test.ts`) MUST
  assert that every key in English exists, non-empty, in every locale. New keys MUST be translated into all locales
  in the same change; English copies MUST NOT be left as placeholders in other locales.
- **I18N-4** The public UI MUST have a **Settings** dialog with at least language, theme (UI-2: **Automatic**,
  **Dark** and **Light**, as a labelled radio group or select, A11Y-5) and font scale, plus time zone (`Auto` or a fixed
  UTC offset) if the app shows times, and **Export preferences** and **Import preferences** (PRF-1). The fixed offsets
  MUST be exactly these 39, offered in this order, so a time zone carries over between apps (PRF-2): `-12:00`, `-11:00`,
  `-10:00`, `-09:30`, `-09:00`, `-08:00`, `-07:00`, `-06:00`, `-05:00`, `-04:00`, `-03:30`, `-03:00`, `-02:00`,
  `-01:00`, `+00:00`, `+01:00`, `+02:00`, `+03:00`, `+03:30`, `+04:00`, `+04:30`, `+05:00`, `+05:30`, `+05:45`,
  `+06:00`, `+06:30`, `+07:00`, `+08:00`, `+08:45`, `+09:00`, `+09:30`, `+10:00`, `+10:30`, `+11:00`, `+12:00`,
  `+12:45`, `+13:00`, `+13:45`, `+14:00`. An app MAY label them as it likes (e.g. `UTC+05:30`). Preferences MUST be
  stored in `localStorage["agt_<app_snake>_settings"]` and shared by the public UI and the admin dashboard; an admin
  preferences dialog, where an app has one, MUST offer the same theme choice. The default language MUST be English; apps
  MUST NOT auto-detect it unless the app's AGENTS.md says so.
- **I18N-5** Apps MUST format dates, times and numbers with `Intl` using the chosen locale and time zone. Server
  error `message`s are English (API-6); the client translates them (I18N-6).
- **I18N-6** **Translated errors.** The client MUST show every error in the user's language:
  - `src/translations.ts` (and `src/admin/i18n.ts` for admin-only codes) MUST have one string for every standard `error`
    code, every standard field `code` (API-6) and every app-specific code, in all locales, with `{{param}}` placeholders
    (I18N-2) filled from `params` by `formatTranslation()`. Field strings also MUST get the translated field label as
    `{{field}}`. Example: `too_long` → `"{{field}} must be at most {{max}} characters."`.
  - `src/lib/errors.ts` MUST export `errorText(error, translations)` and `fieldErrorText(fieldError, label,
    translations)`; FE-5 MUST use only these. They fall back to the server's English `message` only for a code the
    client does not know (e.g. an older client talking to a newer server).
  - The shared validators (FE-6) MUST return `FieldError`s with `code` and `params`, so a form shows the same translated
    text whether the client or the server found the problem.

### 17.1 Preferences file

Anyone using an AGT app, signed in or not, can carry their preferences to another browser, another device or another
AGT app in one file. The file holds settings and preferences and the user-owned lists FE-3 allows (such as
bookmarks), never server data or content.

- **PRF-1** **Export and import.** The Settings dialog (I18N-4) MUST offer **Export preferences** and **Import
  preferences**, to everyone, signed in or not.
  - **Export** MUST download the file of PRF-2 with the browser's current values, built in the browser: no server route.
  - These two replace any other export or import of the Settings dialog's own values: an app MUST NOT have a second pair
    of buttons for them. Exports of other things (e.g. the AGT Event Calendar's bookmarks CSV in its Bookmarks dialog)
    stay where they are.
  - **Import** MUST read a file the user picks (`<input type="file" accept="application/json,.json">`) in the browser
    and apply it (PRF-4). The file MUST NOT be uploaded.
  - Every string, notice and error of both MUST be translated in every locale (I18N-3), and status changes MUST be
    announced (A11Y-4).
- **PRF-2** **The file.** It MUST be UTF-8 JSON, named `agt-preferences-<ISO timestamp with : and . replaced by ->.json`
  (the timestamp as in BAK-2), for example `agt-preferences-2026-12-20T09-15-00-000Z.json`. The name carries no app
  slug, so the file moves between apps. It MUST be one object with these fields:

  | Field | Type | Value |
  | --- | --- | --- |
  | `format` | string | `agt-preferences` |
  | `formatVersion` | integer | `1` |
  | `createdAt` | string | ISO 8601 UTC, ending in `Z` (API-7) |
  | `locale` | string | One of the I18N-1 codes |
  | `timeZone` | string | `"auto"`, or one of I18N-4's fixed offsets as `±HH:MM` (e.g. `"+05:30"`, `"-03:00"`, `"+00:00"`). Only in apps with a time zone setting (I18N-4); an app that shows no times leaves it out |
  | `fontScale` | number | `1`, `1.25`, `1.5`, `1.75` or `2` (A11Y-6) |
  | `theme` | string | `"auto"`, `"dark"` or `"light"` (UI-2) |
  | `apps` | object | One object per app, keyed by its slug (§2.1, e.g. `event-calendar`); may be empty |

  Every export MUST have every field of this table, except `timeZone` where the table says so.

  An app's export MUST hold the shared keys and only its own entry in `apps`; any app MUST read the shared keys of
  another app's file (PRF-4). Its own entry holds:
  - its own preferences, under the names it chooses (e.g. the AGT Event Calendar's `anthem`);
  - its user-owned lists (FE-3), e.g. `bookmarks`, an array of IDs;
  - for a signed-in member, the member's server-side preferences, if the app has any, under `member` (e.g.
    AGT Galactic Trivia's leaderboard opt-in). Visitors' files have no `member`.

  The app's README MUST list the fields of its entry, with their values. Example, exported by the AGT Event Calendar:

  ```json
  {
    "format": "agt-preferences",
    "formatVersion": 1,
    "createdAt": "2026-12-20T09:15:00.000Z",
    "locale": "fr",
    "timeZone": "+01:00",
    "fontScale": 1.5,
    "theme": "light",
    "apps": {
      "event-calendar": { "anthem": "mute", "bookmarks": ["3f6c1a52-8b3e-4d1f-9a27-5c0e2b7d9f14"] }
    }
  }
  ```

- **PRF-3** **Stored values stay as they are.** PRF-2 fixes the file, not an app's `localStorage` object. An app
  that stores other names or values (e.g. `language` for `locale`, `Auto` or `UTC+05:30` for a time zone, `'1.5x'` or
  `'1.5'` for a font scale) MUST convert them when it writes and reads the file. The conversion MUST live in
  `src/lib/` with `node:test` tests (FE-8), for every value of the four shared keys.
- **PRF-4** **Import rules.** Import MUST follow these steps:
  1. A file larger than 256 KiB, one that is not valid JSON or not an object, or whose `format` is not
     `agt-preferences` (except the older files below), is refused with a translated error and changes nothing. A `formatVersion` newer than the
     app knows is refused the same way; an older one is read by the rules of its version. **Older files:** an app
     that exported its settings in its own format before spec 9.0.0 (an object without `format`, e.g.
     `{ fontScale: '1x', locale, timeZone: 'UTC+05:30', anthem }`) keeps importing those files: their old field names and values are converted as PRF-3 does, then applied by
     steps 2 to 5, so one invalid value is skipped instead of refusing the file and files people saved still work; it no longer writes them.
  2. Each shared key and each field of the app's own entry that is present and valid replaces the current value.
     A field that is missing keeps the current value; one that is invalid is skipped. Unknown fields, `createdAt`,
     and other apps' entries are ignored. A list replaces the current list; its invalid items are dropped.
  3. `member` is applied only while a member is signed in, through the app's own member routes (e.g.
     `PUT /api/member/preferences`), with the CSRF header (SEC-5) and audited like any member write (LOG-11). For a
     visitor it is skipped.
  4. The dialog then shows, in a `role="status"` region, how many values were applied and names each skipped field
     (its translated label, or the field name for unknown ones in the app's own entry), and why: invalid, or members
     only.
  5. The UI applies the new language, time zone, font scale and theme at once, without a reload (UI-2).

  The validators of the shared keys and the app's entry MUST be the ones the Settings dialog uses (FE-6); a value the
  dialog cannot offer is invalid. An app without a time zone setting MUST ignore `timeZone`, like an unknown field, and
  not name it as skipped.
- **PRF-5** **Tests.** `node:test` tests MUST cover the conversion (PRF-3) and every import rule of PRF-4: a valid file,
  each refused file, invalid and unknown fields, another app's entry, and `member` for a visitor and for a member.
  The browser tests (TEST-6) MUST export a file, change the settings, import it again, and check that the settings
  are back; and import a file with an invalid field and check the notice.

## 18. Deployment

Installation instructions assume Ubuntu 24.04 or 26.04 LTS, or Debian 12 or 13. Both methods MUST be documented in
`README.md` and kept working.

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
  # Postgres apps: install postgresql-client-<server major> from the PGDG apt repository here (BAK-6).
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

- **DEP-2** `docker-compose.yml` MUST follow this template (SQLite app):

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
- **DEP-3** Postgres apps MUST add a database service and wire it up as this template does. The database port MUST NOT
  be published. The image's bootstrap superuser (`postgres`) MUST be used only by the init script on first start; the
  app MUST connect as the non-superuser `agt_<app_snake>` (DATA-11) and MUST NOT receive the superuser password, which
  lives in `.env.db`, a file only the `db` service reads.

  ```yaml
  services:
    <app>:
      # ...as above, plus:
      environment:
        AGT_<APP>_DATABASE_HOST: db
      depends_on:
        db:
          condition: service_healthy
    db:
      image: postgres:18-bookworm
      restart: unless-stopped
      env_file: .env.db                      # POSTGRES_PASSWORD (the bootstrap superuser's) only
      environment:
        AGT_<APP>_DB_PASSWORD: ${AGT_<APP>_DB_PASSWORD:?Set AGT_<APP>_DB_PASSWORD in .env}
      volumes:
        - <app>-db:/var/lib/postgresql
        - ./deploy/postgres-init:/docker-entrypoint-initdb.d:ro
      security_opt:
        - no-new-privileges:true
      healthcheck:
        test: ["CMD-SHELL", "pg_isready -U postgres -d agt_<app_snake>"]
        interval: 10s
        timeout: 5s
        retries: 5

  volumes:
    <app>-data:
    <app>-db:
  ```

  `deploy/postgres-init/10-app-role.sh` (run once, when the volume is empty):

  ```sh
  #!/bin/sh
  set -eu
  psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname postgres \
    -v app_password="$AGT_<APP>_DB_PASSWORD" <<'SQL'
  CREATE ROLE agt_<app_snake> LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE PASSWORD :'app_password';
  CREATE DATABASE agt_<app_snake> OWNER agt_<app_snake>;
  CREATE DATABASE agt_<app_snake>_preview OWNER agt_<app_snake>;
  SQL
  ```

  `.env.db.example` MUST hold one line, `POSTGRES_PASSWORD=`, with a comment that it is the database superuser's
  password, needed only by the `db` container and for maintenance with `docker compose exec db psql -U postgres`.
  `.env.db` is covered by REPO-2's `.env.*` rule and MUST NOT be included in backups.

- **DEP-4** `.env.example` MUST document each variable with comments, including the first-run instructions:

  ```dotenv
  # <App Name> secrets and bootstrap values (.env)
  # Copy to .env. Never commit .env; it is never included in backups.

  # Temporary setup password, used ONLY on first run to create the single admin
  # account at /admin. It does not become the admin password.
  # After creating the admin account, REMOVE this line and restart
  # (docker compose up -d, or sudo systemctl restart agt-<app>).
  # While it is still set, the server logs a warning at every start.
  AGT_<APP>_SETUP_PASSWORD=

  # Postgres apps only: password of the agt_<app_snake> database role.
  # AGT_<APP>_DB_PASSWORD=

  # Apps with AGT sign-in only: the API key AGT IAM gave this installation's App ID
  # (README, AGT sign-in). Leave it out while AGT sign-in is off.
  # AGT_<APP>_IAM_API_KEY=

  # Apps with Discord webhooks only: each webhook's URL (README, Discord; DSC-1).
  # Leave them out while Discord is off.
  # AGT_<APP>_DISCORD_<NAME>_WEBHOOK_URL=
  ```

- **DEP-5** The README's upgrade steps (VER-13) MUST be: read the CHANGELOG upgrade notes and download a backup, then
  `git fetch --tags && git checkout vX.Y.Z && docker compose up -d --build`. Migrations run at startup. Install
  instructions MUST likewise check out the latest release tag after `git clone`.

### 18.2 Local installation (Ubuntu / Debian)

- **DEP-6** The local method MUST be a systemd service. The README MUST document these steps (adapted per app):

  ```bash
  # 1. Node.js 26 from NodeSource, and build tools for native modules
  curl -fsSL https://deb.nodesource.com/setup_26.x -o /tmp/nodesource_setup.sh
  sudo -E bash /tmp/nodesource_setup.sh
  sudo apt-get install -y nodejs git build-essential python3

  # 2. System user and code
  sudo useradd --system --home-dir /var/lib/agt-<app> --shell /usr/sbin/nologin agt-<app>
  sudo git clone https://github.com/<owner>/agt_<app_snake>.git /opt/agt-<app>
  sudo git -C /opt/agt-<app> checkout vX.Y.Z   # the latest release (VER-13)
  cd /opt/agt-<app>
  sudo npm ci && sudo npm run build && sudo npm prune --omit=dev

  # 3. Configuration
  sudo mkdir -p /etc/agt-<app>
  sudo cp config.example.yaml /etc/agt-<app>/config.yaml
  sudo cp .env.example /etc/agt-<app>/.env
  sudo chmod 600 /etc/agt-<app>/.env
  # Edit /etc/agt-<app>/config.yaml: set storage.dataDir: /var/lib/agt-<app>
  # Edit /etc/agt-<app>/.env: set AGT_<APP>_SETUP_PASSWORD

  # 4. Service
  sudo cp deploy/agt-<app>.service /etc/systemd/system/
  sudo systemctl daemon-reload
  sudo systemctl enable --now agt-<app>
  ```

  Postgres apps MUST add: install PostgreSQL `<major>` from the PGDG apt repository
  (`sudo apt-get install -y postgresql-common && sudo /usr/share/postgresql-common/pgdg/apt.postgresql.org.sh`,
  then `sudo apt-get install -y postgresql-<major>`), create the role and database
  (`sudo -u postgres createuser --pwprompt --no-superuser --no-createdb --no-createrole agt_<app_snake>`,
  `sudo -u postgres createdb --owner agt_<app_snake> agt_<app_snake>` and
  `sudo -u postgres createdb --owner agt_<app_snake> agt_<app_snake>_preview`), put the password in `.env` as
  `AGT_<APP>_DB_PASSWORD`, and add `After=postgresql.service` / `Wants=postgresql.service` to the unit.
- **DEP-7** `deploy/agt-<app>.service` MUST follow this template:

  ```ini
  [Unit]
  Description=<App Name>
  After=network-online.target
  Wants=network-online.target

  [Service]
  Type=simple
  User=agt-<app>
  Group=agt-<app>
  WorkingDirectory=/opt/agt-<app>
  Environment=NODE_ENV=production
  Environment=AGT_<APP>_CONFIG_FILE=/etc/agt-<app>/config.yaml
  EnvironmentFile=-/etc/agt-<app>/.env
  ExecStart=/usr/bin/node dist-server/index.mjs
  Restart=on-failure
  RestartSec=5
  StateDirectory=agt-<app>
  StateDirectoryMode=0750
  UMask=0027
  NoNewPrivileges=true
  ProtectSystem=strict
  ProtectHome=true
  PrivateTmp=true
  PrivateDevices=true
  ProtectKernelTunables=true
  ProtectKernelModules=true
  ProtectControlGroups=true
  RestrictSUIDSGID=true
  RestrictNamespaces=true
  LockPersonality=true
  CapabilityBoundingSet=

  [Install]
  WantedBy=multi-user.target
  ```

  It MUST NOT add `MemoryDenyWriteExecute=true`: it breaks the V8 JIT.
- **DEP-8** The README's First run section MUST give the local equivalent of "remove the setup password and
  restart": delete the line from `/etc/agt-<app>/.env`, then `sudo systemctl restart agt-<app>`. Logs:
  `journalctl -u agt-<app>`.
- **DEP-9** The README's local upgrade steps (VER-13) MUST be: read the CHANGELOG upgrade notes and download a backup,
  then `cd /opt/agt-<app> && sudo git fetch --tags && sudo git checkout vX.Y.Z && sudo npm ci && sudo npm run build &&
  sudo npm prune --omit=dev && sudo systemctl restart agt-<app>`.

### 18.3 TLS reverse proxy

- **DEP-10** `deploy/Caddyfile.example` MUST follow this template:

  ```caddyfile
  <app>.example.org {
      reverse_proxy 127.0.0.1:<port>
  }
  ```

  The README MUST say that, with a proxy, the operator sets `server.trustProxy` to the address the app sees the proxy
  connect from: `127.0.0.1` for a local installation, or the Docker network's gateway or the proxy container's
  address/CIDR for Docker. Keep `session.secureCookie: auto`. The defaults (SEC-4) already suit a proxy on the same
  host. Only if the proxy runs on another machine, set `server.host` (local) or the published address in
  `docker-compose.yml` (Docker) to an interface that proxy can reach, and restrict that port to the proxy's address with
  a firewall.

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
  needed. Server tests MUST use `createTestServer()` from `server/test/helpers.ts`, which creates a temp data dir, a
  cheap ALTCHA cost, and returns `{ app, context, close() }`; tests call `app.inject()` and MUST close servers in
  `after()`. Postgres apps MUST create a unique database per test server, and its preview database, through the server
  given by `AGT_<APP>_TEST_DATABASE_URL` (a role with `CREATEDB`, used only by tests), and drop both on close; the app
  inside the test MUST connect as a non-superuser role, as in production.
- **TEST-4** Tests MUST cover at least:
  - first-run setup: a setup password longer than 1024 characters stops startup while no admin exists (AUTH-5);
    a username that is empty after trimming, or 65 characters long, is rejected with `400` (AUTH-3);
    unset password (503), wrong password (401), reuse of setup password (400), missing CSRF
    header (403), success (201 + session), disabled after setup (410) even while the variable is set;
  - password hashing: hash a password and verify it with the exact production options (AUTH-2), and a wrong
    password fails verification; stored hashes with hostile or unsupported parameters (for example `N = 2^30`,
    `r = 1024`, `p = 0`, `N = 16384`), a wrong field count, a non-numeric or leading-zero parameter, and a salt or
    hash of the wrong length are rejected with `401 invalid_credentials` without calling scrypt (spy on it); a
    backup whose admin hash fails the check is rejected by the preview;
  - login, logout, session expiry, password change ends other sessions;
  - every admin route rejects requests without a session (401) and mutations without CSRF (403);
  - members (if any, §9.4): every member route rejects requests without a member session (401) and mutations
    without CSRF (403); the member cookie is refused on admin routes and the Admin cookie on member routes; roles
    are enforced on the server (403); member sign-in, the dummy-hash path and the rate limit; every MEM-7 change
    that ends access deletes the member's sessions; a backup has no member sessions and a restore empties them;
  - AGT sign-in (if any): the tests of IAM-11;
  - Discord webhooks, a fetched list and an embed (if any): the tests of DSC-7, FET-7 and EMB-3;
  - Remember me (if any): the tests of MEM-11;
  - config: unknown key and invalid value rejected; precedence; `409 defined_in_config`;
  - OpenAPI completeness (API-13);
  - security headers and CSP present on HTML and API responses;
  - uploads: magic-byte detection, SVG rejected, mismatched type rejected, size limit; each kind of reader of SEC-9
    and `404` for everyone else, also for an unused upload; a content write that references an upload its writer
    cannot read is refused (SEC-9);
  - uploaded files (if any, §7.4):
    - uses and `unused_since` change with the content write, and revisions, drafts and restorable deleted content
      count as uses;
    - the expiry job deletes the row and the file of exactly the uploads unused for more than 24 hours, and waits
      during a backup;
    - every Images tab route needs the Admin session, and each write the CSRF header;
    - a delete removes the file, the row and the uses, and empties a structured reference; the clean-up removes
      only unused uploads;
    - in apps where members upload: a member lists and deletes only their own uploads (anyone else's is `404`),
      `409 image_in_use`, `403 member_images_closed` while the setting is off, and the setting cannot be changed
      through the API while `config.yaml` sets it (CFG-8);
    - the upgrade migration starts the 24 hours at the upgrade (UPL-8);
    - a delete of unused uploads that races a content write adding a use leaves the upload and its file in place, and
      a content write that references a deleted upload gets `400` (UPL-2; Postgres apps with two connections);
    - a member's delete of an image in use only in their own content, racing another member's write that adds a use,
      either refuses with `409 image_in_use` or refuses that write with `400 validation_failed` and field code
      `not_allowed`, never content using a deleted image (UPL-2, UPL-5);
    - the image route (`auth: 'viewer'`) shows a visitor public images only, never reads the Admin cookie, and
      never answers `401` (MEM-5);
  - ALTCHA (if present): valid, replayed, expired;
  - backup round trip; restore preview; tampered checksum rejected; newer schema refused; locked settings
    skipped; `config.yaml` never written; pre-restore backup created;
  - snapshots (BAK-13 to BAK-16): a scheduled snapshot is taken when due and not before, restores, and has mode
    `0600`; retention keeps the newest `keep` files of each kind and never the newest, the pre-restore backup BAK-11
    names, an old-style pre-restore file or another file; too little space skips the snapshot with a server log
    `error` and the `warning`; a pending migration takes a pre-migration snapshot first, and a failed one refuses
    startup without migrating; the snapshot routes reject names that are not listed snapshots; restoring a
    snapshot runs the full preview; a restore whose pre-restore snapshot fails the free-space check answers
    `507 insufficient_space` and changes nothing; retention ignores old-style pre-restore files; in
    `restore_failed` the recovery session lists, downloads and restores the pre-restore snapshot; Postgres apps: two
    processes take one scheduled snapshot, a process that starts while another takes a snapshot waits, then
    snapshots and migrates, and a starting process leaves another process's `.partial` file alone;
  - backup format: the manifest has exactly the BAK-2 fields, lists every entry but itself, and uses safe relative
    paths; an archive with an unlisted entry, a missing listed entry, a `..` path or a newer `formatVersion` is
    rejected (BAK-2, BAK-7);
  - data writes (BAK-8): every entry of `apiRoutes` declares `writesData` (iterate the table, SRV-12); calling a
    repository or upload function that writes the main database or `uploads/` outside `withDataWrite()` throws, and a
    log store or session write does not; the whole server test suite runs with that check on, so any route or job that
    writes without declaring it fails; `GET` routes, including `GET /api/altcha/challenge` on a fresh database, write
    nothing to the main database;
  - concurrency (BAK-8, BAK-9): a write started during a backup waits and then succeeds, and the backup holds either
    none or all of that write (database row and upload); a write **already in progress** when the backup starts
    (held open by a test hook) finishes before the snapshot and is all in the backup; a write still running after
    the 30-second drain makes the backup return `409 conflict` and change nothing (use an injectable clock or a
    shorter test limit); a second backup or restore gets `409 conflict`; during a restore every `/api/` route except
    health returns `503 maintenance` with `Retry-After`, and health returns `{ "status": "maintenance" }`;
  - Postgres apps, two processes (BAK-12): run a second app instance against the same database and data directory
    (a second `buildApp()` with its own pool and control connection, or a second process):
    - a backup started on one makes writes on the other wait and includes a write the other had in progress (held
      open by a test hook); a write held open past 30 seconds makes the backup return `409 conflict`;
    - a follower paused (test hook) for longer than its poll interval with a write in progress cannot write into a
      snapshot: the backup waits for it or gives up with `409`;
    - a backup or restore on one gets `409 conflict` while the other runs one;
    - a restore started on one waits for, or gives up with `409` and nothing changed on, each of these in the other
      (activity lock): a deliberately held read, a job that does not write, an upload download held open, and a new
      request arriving before the other process has polled the new state; during a backup, reads in the other
      process keep working;
    - closing a follower's control connection aborts its requests in progress with `503` and it serves `/api/`
      again only after taking a new lease;
    - admission: with one long request holding process B's lease, commit `restore` from process A and send B a
      second request before B polls: its handler never starts and it gets `503`; the first request finishes or the
      restore gives up with `409` after 30 seconds;
    - recovery admission: enter `restore_failed` with no lease held anywhere, then with the recovery session call
      `GET /api/admin/session`, preview and restore successfully, each through the activity lease; another session
      gets `503` throughout; afterwards no advisory lock is held (`pg_locks`);
    - backup start: a test hook pauses the owner between setting `backup` and taking the write lock; a write issued
      in that gap waits and succeeds after the backup, which contains all of it or none;
    - during a restore on one, the other returns `503 maintenance` and health `maintenance`, and afterwards serves
      the restored data with a new pool and no sessions;
    - a process started while a backup or restore runs serves no writes until it finishes, and runs no app
      migration until it finishes;
    - two processes started at the same moment on an empty database both start, and `CONTROL_MIGRATIONS`,
      `LOG_MIGRATIONS` and the app migrations each ran once; a control schema newer than the app stops startup;
    - closing the owner's control connection mid-backup or mid-restore stops the owner's own work (no file written
      after the close, the child process killed), returns the other process to `idle` (backup) or puts it in
      `restore_failed` with the marker file written (restore), and no write runs in between;
    - the same advisory key held in another database of the same server is ignored;
  - recovery restore (BAK-11): force a rollback failure, then with the recovery session preview and restore a known
    good archive: the app returns to `idle`, and the marker file and (Postgres) the recovery state are cleared only
    after success; a recovery restore that fails leaves `restore_failed`, the marker and the recovery session as
    they were; another session cannot start one; a normal backup or restore during `restore_failed` gets `409`;
    Postgres: after a `409` because the state was not `idle`, the operation lock is free again, and a recovery
    restore started from a different process than the one that failed works;
  - recovery (BAK-11): after a failed rollback the restoring admin's session works for `GET /api/admin/session`
    (returning their username) and `POST /api/admin/restore` only, and stops working at its expiry; any other session
    gets `503`; Postgres apps: when the owner dies mid-restore, the other process accepts the recovery session it
    stored at the start; startup refuses with the marker file and the state, with only the marker file, and with
    only `restore_failed` in the state;
  - failure (BAK-10, BAK-11): a failure injected after the swap, and one injected into the step 6.1 transaction,
    each roll back and leave the data, the settings and the sessions as they were; a failure injected into deleting
    the set-aside paths still returns `200`, lists the paths as warnings and releases the lock; a failure injected into the rollback leaves the app in maintenance with `restore-failed.json`
    written, and a restart then refuses to start;
  - Postgres apps: a backup's dump has entries only in `public`, and a restore, including one from a dump that does
    contain the `logs` schema, leaves the log rows and `log_meta` unchanged (BAK-2, BAK-4, LOG-17);
  - Postgres preview (BAK-3): dumps that contain a function, a trigger, a view, an extension, an event trigger, an
    unexpected schema, an unknown table or an ACL entry are each rejected with `422` before anything is restored; a
    dump with a newer schema version, a missing table or a bad admin hash is rejected after the preview restore; the
    preview database is empty after every preview, including a failed or timed-out one; a second preview at the same
    time gets `409`; the live data is unchanged by any preview; a process started while a preview is paused (test
    hook) leaves the preview database alone, the preview completes, and the database is empty afterwards;
  - Postgres rollback (BAK-10): with an incoming archive whose dump IDs and schema version differ from the live
    database, a failure injected after the live restore rolls back to exactly the original rows and uploads, using
    the rollback list written in BAK-4 step 3; the list is deleted with its pre-restore backup;
  - Postgres role (DATA-11): the app refuses to start when connected as a superuser;
  - migrations from an empty database and from each released schema version;
  - translation completeness for public and admin strings, including a string in every locale for every standard
    and app-specific `error` code and field `code` (I18N-6);
  - error bodies: every `400 validation_failed` response has a `code` on each field error, and `rate_limited`,
    `maintenance`, `file_too_large`, `field_too_large` and `defined_in_config` carry their `params` (API-6);
  - versioning (§21): `package.json` holds a valid SemVer version (VER-1); the newest `CHANGELOG.md` heading is
    that version; every major version's section has **Upgrade notes**; `/api/openapi.json` reports the same
    version;
  - every shared validator in `src/lib/validation.ts`;
  - logging (§13):
    - every non-GET `/api/` route, and every `audit: true` GET route, writes an audit entry, with the right
      `outcome` for success, validation failure, 401/403 and 429 (iterate `apiRoutes` as in API-13);
    - failed setup and login attempts are audited and coalesced, with `count` growing;
    - `ip_hash` is set and no raw IP address appears in either log;
    - `details` never contains passwords or the submitted values of failed fields;
    - startup and migrations write server log entries, `debug` entries and request access logs do not, and a
      500 writes a server log entry that shares the audit entry's `request_id`;
    - retention deletes by age and by cap, removing non-success audit entries first, and respects the 30-day
      audit minimum;
    - backups contain no log data, and a restore leaves both logs in place and appends its own audit entry;
    - clearing the server log works and is audited, and no route can delete audit entries;
    - the warnings/errors summary and the "seen" marker;
    - CSV exports neutralize formula-like cells.
- **TEST-5** A test MUST NOT be skipped, disabled or weakened to make a change pass.

### 19.1 Acceptance tests

`npm run check` tests the server and shared logic. The rules below cover what it cannot: the UI in a real browser,
accessibility, the two installation methods, and upgrades. Each MUST pass before every release; the release PR
records the results (VER-12).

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
    embed, `/embed?theme=dark` with `colorScheme` `light` and the bundle blocked loads dark, and so does each value
    in its `data-theme-map` that maps to `dark`;
  - no horizontal page scroll (`scrollWidth <= innerWidth`) at 300, 520, 640, 760 and 1180 px wide, and at 300 px
    with the 2× font scale (UI-12, A11Y-6);
  - status messages appear in a `role="status"` or `aria-live` region (A11Y-4);
  - in apps with uploads, the Images tab (UPL-4) and, where members upload, the **My images** page (UPL-5): deleting
    an image and removing unused images, each after its confirmation;
  - exporting and importing preferences (PRF-5);
  - the footer (UI-18).
- **TEST-7** **Manual accessibility check.** Before every release, a person MUST check what automated tests
  miss, and tick this list in the release PR:
  - every public and admin flow works with the keyboard alone, with a visible focus indicator;
  - a screen reader (NVDA with Firefox, or VoiceOver with Safari) announces the main flows, dialogs and status
    messages sensibly;
  - any colour pair added since the last release meets the A11Y-1 contrast ratios;
  - the UI works at 200 % browser zoom and at the 2× font scale, and with `prefers-reduced-motion` on (UI-11);
  - every locale renders, including Thai, Chinese, Hindi and Japanese in the fallback fonts (UI-3).
- **TEST-8** **Installation smoke tests.** Before every release, both installation methods MUST be run from a
  clean checkout of the release commit, following the README exactly:
  - **Docker Compose** (DEP-1, DEP-2): create `config.yaml` and `.env` with a setup password,
    `docker compose up -d --build`, wait until `docker compose ps` reports the service `healthy`, then check that
    `curl -fsS http://127.0.0.1:<port>/api/health` succeeds, that `/api/setup/status` reports
    `{ adminExists: false, setupPasswordConfigured: true }`, and that the port is published on `127.0.0.1` only
    (SEC-4). Finish with `docker compose down -v`.
  - **Local installation** (DEP-6 to DEP-8): on any one of the supported hosts, Ubuntu 24.04 or 26.04 LTS or Debian 12
    or 13 (a VM, or a container that runs systemd), follow the README's steps; `systemctl is-active agt-<app>` reports
    `active`, the same `curl` checks pass, and `journalctl -u agt-<app>` shows no errors.
  - **Behind a proxy** (AUTH-8, DEP-10): a server test (part of TEST-4) MUST check that with `server.trustProxy` set, a request
    from the proxy address with `X-Forwarded-Proto: https` gets a session cookie with `Secure`, and that without
    `trustProxy` the header is ignored.
- **TEST-9** **Upgrade and rollback test.** Before every release except an app's first, the upgrade from the
  previous release tag MUST be tested with at least the Docker method, following the README (VER-13): install the previous tag,
  complete setup, create sample data (at least one of each resource and one upload) and download a backup; upgrade
  to the release commit as *Upgrading* says (and as the upgrade notes say, for a major version); check that the data
  is intact, the migrations ran (server log) and the dashboard shows the new version (VER-2); then roll back as
  *Rolling back* says and check that the previous version runs with the restored data.

Backups under concurrent writes and failures during a restore are covered by server tests (TEST-4, BAK-8 to BAK-11).

## 20. Documentation

### 20.1 README.md (for operators)

- **DOC-1** `README.md` MUST start with the title, the AI disclosure line, verbatim
  (`> **AI Disclosure:** This software was created using generative AI.`), with nothing added that claims human review
  or any other verification,
  a one-paragraph description and the self-hosting guarantees (no cloud, no CDNs, no outbound requests except the
  optional features of SEC-14 the app has, while they are on (IAM-12, DSC-3, FET-1), where data lives). Then these
  sections, in order:
  1. **Contents**
  2. **Installation**: *Docker Compose* (§18.1) and *Local installation (Ubuntu/Debian)* (§18.2), both checking
     out a release tag, *TLS and reverse proxies*, *Upgrading* (read the upgrade notes in `CHANGELOG.md`, back up,
     check out the new tag) and *Rolling back* (VER-13)
  3. **First run** (AUTH-5/6, including removing the setup password and restarting, for both methods)
  4. **Configuration reference**: sources, precedence, table of config-file-only keys, table of
     dashboard-editable keys (key, default, description)
  5. **Admin dashboard**: one bullet per tab
  6. App-specific sections (features, imports), and **Members** (MEM-1) and **AGT sign-in** (IAM-12) when the app
     has them; **Discord** (the webhooks, their variables and every message each sends, DSC-3), the fetched list
     (its source and what a fetch changes, FET-4) and the **Embed** (the `<iframe>` code, its options and
     `embed.allowedOrigins`, EMB-2) when it has them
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
      `insufficient_space` (free space, or `backup.auto.minFreeBytes: 0`, BAK-4 step 3), recovering from a failed restore by hand with the pre-restore backup, then
      clearing the `restore-failed.json` marker and (Postgres) the `restore_failed` state (BAK-11), and deleting `*.restore-old-*` paths a restore could not remove
      (BAK-4); pointing to the Server log tab first)
  12. **Credits** (every bundled font with its authors, licence and source, UI-15)

### 20.2 AGENTS.md (for agents)

- **DOC-2** **AGENTS.md.** `AGENTS.md` MUST be the agent entry point, and `CLAUDE.md` MUST contain only
  `@AGENTS.md`. It MUST have exactly this shape, in this order, with these headings:

  | Part | Content |
  | --- | --- |
  | `# Agent guide — <App Name>` | At most two paragraphs: what the app is, its stack, its database engine and why (DATA-2), how it is deployed |
  | `## Spec` | The pinned copy `docs/agt-webapp-spec.md` with the version and tag it follows (SPEC-2), and links to `docs/agt-webapp-rules.json`, `docs/agt-app-profile.json` and `docs/agt-deviations.json`, saying to use them to find the rules that apply and the ones the app does not meet (SPEC-5, SPEC-6, DOC-3) |
  | `## Branches` | The default branch, and any branch that MUST NOT be pushed to and why |
  | `## Commands` | The `package.json` scripts (TEST-1) and how to run a single test file |
  | `## Where things live` | The top-level folders and the few entry files an agent starts from, one line each, then a link to `docs/FILES.md` |
  | `## Conventions and gotchas` | The app's own rules that the spec does not already state, one bullet each, naming the file or symbol they concern |
  | `## Deviations from the AGT web app spec` | One line linking `docs/agt-deviations.json` (DOC-3), never a list of its own |

  - **Size budget.** `AGENTS.md` MUST be at most 12,288 bytes (12 KB), so an agent can always read it whole. It MUST
    NOT repeat the spec: a convention that only restates a rule names the rule ID instead. The app's tests (TEST-1)
    MUST check the size and the headings.
  - **File map.** `docs/FILES.md` MUST map every source folder and every file an agent may need to change to its
    purpose (path → purpose table), and MAY be as long as it needs. Agents read it when they look for a file, not
    on every task.
  - **Kept current.** Both files MUST be updated in the same PR as the code they describe.
- **DOC-3** **Deviations file.** Every app MUST keep `docs/agt-deviations.json`, the only list of the rules it does
  not meet, or meets differently, in the spec version it pins: every MUST it breaks and every SHOULD it does not
  follow. It MUST be a JSON object with exactly the keys `specVersion` (the version of its pinned copy, SPEC-2) and
  `deviations`, an array (`[]` if there are none) of objects with these keys:

  | Key | Value |
  | --- | --- |
  | `rules` | A non-empty array of the rules it breaks: rule IDs listed in `docs/agt-webapp-rules.json`, only those the app does not meet, never every rule of a section. For binding text without an ID (a principle, a section's introduction), its section as `"§N"` or `"§N.M"`, listed in the index's `sections` |
  | `status` | `permanent` (kept on purpose, agreed with the maintainer) or `to-fix` |
  | `fixIn` | With `to-fix` only, and then required: the one app version (§21) whose release removes it, e.g. `"4.0.0"`. A deviation removed over several releases is one entry per release, each with its own `differs` |
  | `issue` | Optional: the app repository's issue that agreed or tracks it, e.g. `"#66"` |
  | `differs` | What the app does instead, in plain text |
  | `reason` | Why |
  | `limits` | Optional: the limits the app keeps to and the tests that check them |

  - **Kept current.** The PR that adds, narrows or removes a deviation MUST update the file in the same PR, and the PR
    that removes the last part of one MUST delete its entry. A deviation that is not in the file is a bug (§0).
  - **Checked.** The app's tests (TEST-1) MUST check the file: the exact keys and types above, `fixIn` exactly when the
    status is `to-fix`, `specVersion` equal to the profile's (SPEC-6), and every rule ID and section present in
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
  - **Operator break**: a removed or renamed `config.yaml` key, environment variable, Compose service or volume,
    install path, systemd unit or default port; a changed default that changes how existing installations behave;
    a change that stops backups made by the previous version from being restored.
  - **Irreversible data change**: a migration that deletes or rewrites existing data (dropping a table or column
    that holds data, transforming stored values). Migrations that only add schema are not major (VER-4).
  - **Raised runtime requirement**: a newer Node.js major, PostgreSQL major, Ubuntu/Debian release or Docker Compose
    feature than the previous version needed.
  - **Database engine change** (DATA-1).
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

- **VER-7** New apps MUST start at `0.1.0`. While the major version is 0, a change that VER-3 calls major MUST bump the
  MINOR version, and everything else PATCH. The app MUST release `1.0.0` when it is first deployed to a live instance;
  from then on VER-3..6 apply in full.

  Release candidates `X.Y.Z-rc.N` (N from 1) MAY be tagged to test a release before it ships. Set the version to
  `X.Y.Z-rc.N` in a PR, tag it, then set it back to `X.Y.Z` for the release. Release candidates MUST NOT run on a
  live instance.

### 21.4 Bumping in each PR

- **VER-8** Each PR that VER-6 does not exempt MUST bump the version in the same PR, relative to the **last released
  version** (the newest `vX.Y.Z` tag, VER-11), to the level its changes need. `main` therefore always carries the
  version that would ship next. If `main` already carries an unreleased bump at that level or higher, the PR MUST
  keep it. Example: after release `2.1.0`, a fix makes `main` `2.1.1`. A new feature then makes it `2.2.0`, and a second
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
  - **Upgrade notes** MUST say exactly what an operator has to do before or after upgrading: back up first; renamed keys
    or variables, old and new; new runtime requirements; one-time steps. Every breaking change in the version MUST have
    a note.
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

- **VER-11** A release MUST be an annotated git tag `vX.Y.Z` (the `package.json` version with a `v` prefix) on a commit
  on `main` where `CHANGELOG.md` has the dated heading for that version, plus a GitHub Release named `vX.Y.Z` whose
  body is that version's CHANGELOG section. Release candidates MUST be marked as pre-releases. Tags MUST NOT be
  moved or deleted: a bad release is fixed by a new patch release.
- **VER-12** Agents prepare releases but MUST NOT publish them on their own. The **release PR** MUST only change the
  version's CHANGELOG heading from `Unreleased` to the release date; its description SHOULD carry the dependency review
  (STACK-6) and MUST carry the results of the acceptance tests (TEST-6 to TEST-9): a passing CI run of
  `npm run test:e2e` on the release commit, the ticked TEST-7 list, and what TEST-8 and TEST-9 checked. A release MUST
  NOT be tagged while any of them fails; fix it in a new PR first. Agents MUST create the tag and the GitHub Release
  only when the maintainer explicitly asks for that release.
- **VER-13** Installations run released versions. The README's install and upgrade steps MUST check out a release
  tag, not `main` (DEP-5, DEP-6, DEP-9), and tell operators to read the CHANGELOG upgrade notes and take a backup
  before upgrading. Downgrading in place is not supported, because an app refuses a newer schema (DATA-4). The README
  MUST document rolling back as: check out the previous tag, then restore the backup taken before the upgrade.

## 22. Agent workflow

- **WF-1** Branches: each app MUST document its branches in `AGENTS.md`. Branches that serve live instances
  (e.g. `staging`, `prod`) MUST NOT be pushed to directly; changes arrive by reviewed PR.
- **WF-2** Commit messages SHOULD be one short imperative sentence ("Add event action toast notifications"), with
  a body when the change needs explaining. They MUST cite requirement IDs when a change implements or deviates from
  this spec.
- **WF-3** Each PR MUST have one concern. Code, tests, translations, README/AGENTS.md and `config.example.yaml` MUST
  change together.
- **WF-4** Agents MUST NOT weaken a security rule (§10, §11, AUTH-*) to make something work. If a rule blocks a
  real need, they MUST stop and propose a spec change (a PR to the spec repository, SPEC-4).
- **WF-5** Before an agent finishes, all of these MUST hold: `npm run check` passes; new strings are translated into all
  locales; new routes have full schemas and appear in `/api/openapi.json`; new config keys are in the schema,
  `config.example.yaml` and the README tables; new tables have a migration; the version is bumped as §21 requires and
  `CHANGELOG.md` has the entries (VER-8, VER-9); the compliance checklist below still holds.

## 23. Compliance checklist

Use this list to review a new app or a large change. Every item must be true or listed in the app's deviations file
(DOC-3).

- [ ] Slug registered; names follow NAME-2; unique default port.
- [ ] Stack and layout match §3–§4; lockfile committed; `npm run check` passes.
- [ ] `npm run test:e2e` passes in CI; every release PR records the TEST-6 to TEST-9 results (§19.1, VER-12).
- [ ] Engine chosen per DATA-1/2 and documented; numbered migrations; UUIDv4 IDs; UTC times.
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
      limits; validated; failed fetches change nothing; new entries unselected (§10.10).
- [ ] Embed (if any): read-only public page; framable only by `embed.allowedOrigins`; every other response keeps
      SEC-1 and SEC-2 (§10.11).
- [ ] Sessions, CSRF header, no CORS, rate limits, CSP and headers (SEC-1..7).
- [ ] Uploads (if any): readable and referenced only as SEC-9 says; uses recorded; unused uploads expire after 24
      hours; Images tab; members manage their own while `uploads.membersManage` is on (§7.4).
- [ ] Uploads checked by magic bytes, no SVG; ZIPs read safely; Markdown rendered safely; no outbound requests
      except the optional features of SEC-14.
- [ ] ALTCHA + rate limit + moderation on every anonymous write (§11), or no anonymous writes.
- [ ] Automatic snapshots: scheduled, pre-migration and pre-restore, kept per kind, listed in the dashboard with
      download, restore and delete; a failed pre-migration snapshot stops startup (§12.4).
- [ ] Backup & restore with the BAK-2 manifest, preview re-run on restore, operation lock with draining (shared through `control.operation` for Postgres) and `503 maintenance`, consistent snapshot, pre-restore backup, atomic swap with health check and rollback, never writes `config.yaml` (§12).
- [ ] Server log and audit log in a separate log store, shown in the admin dashboard with filters, export and the
      error badge; audit via one hook, coalesced, IP-pseudonymized, append-only; retention settings; not in
      backups (§13).
- [ ] Two Vite entries (three with an embed); `apiRequest()`; no client caching of server data.
- [ ] Design tokens verbatim; AGT fonts and logo bundled, with their licence files and a README Credits section (UI-15); portal codes shown in NMS Glyphs Mono with hex
      text (UI-14); reference component classes; responsive to 300 px.
- [ ] The UI-18 footer on every public page: the ten standard links in order, the app's own links after them,
      the copyright line; collapsed on every page view, `inert` while collapsed, Escape closes it; none in the admin
      dashboard or the embed.
- [ ] WCAG 2.2 AA in both themes: dialogs via `useDialog`, labelled icon buttons, live regions, font scale.
- [ ] Automatic, Dark and Light themes in the Settings dialog, stored as `theme`, applied by the unmodified
      `/theme.js` before the first paint; no colour outside the tokens, `color-mix()` and `light-dark()` (UI-2).
- [ ] All 10 locales complete for public and admin strings; no hard-coded UI text.
- [ ] Preferences export and import in the Settings dialog, in the PRF-2 file format, applied in the browser (§17.1).
- [ ] Docker Compose and systemd installs documented and working; healthcheck; non-root; hardened.
- [ ] README sections per DOC-1; AGENTS.md in DOC-2's shape, at most 12 KB, with `docs/FILES.md`; every deviation in
      `docs/agt-deviations.json`, checked by a test (DOC-3).
- [ ] `docs/agt-webapp-spec.md` and `docs/agt-webapp-rules.json` are unmodified copies from a tagged spec release,
      and `AGENTS.md` names its version and tag (SPEC-2, SPEC-5); `docs/agt-app-profile.json` names that version and
      every optional feature the app has (SPEC-6).
- [ ] SemVer version in `package.json`, bumped in each PR (§21); `CHANGELOG.md` with upgrade notes for majors;
      deprecations before removals; releases tagged `vX.Y.Z` with GitHub Releases; installs check out tags.
