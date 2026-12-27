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
    per-app bullet, MUST be a checkbox. Steps MUST NOT come before the first group, and a group's general steps MUST
    NOT come after its `Per app:`. Numbered lists MUST NOT be used.

  `scripts/check_spec.py` MUST check this shape for every major version from 9.0.0 on.

### 0.2 Optional features and the rule index

Some rules apply only to apps that have an optional feature or use one database engine. Each such feature has a tag:

| Tag | An app has it if it … | Rules |
| --- | --- | --- |
| `sqlite` | stores its data in SQLite (DATA-2) | DATA-5 |
| `postgres` | stores its data in PostgreSQL (DATA-2) | DATA-11, BAK-6, BAK-12, DEP-3 |
| `uploads` | stores uploaded files (DATA-9) | §7.4 |
| `members` | has member accounts | §9.4 |
| `iam` | offers AGT sign-in | §9.5 |
| `discord` | posts to Discord webhooks | §10.9 |
| `fetch` | fetches a public list | [§11.2](#112-fetching-a-public-list) |
| `embed` | has an embed page | [§11.3](#113-embeds) |
| `anonymous-writes` | accepts writes from anonymous visitors | [§11.1](#111-anonymous-input-and-altcha) |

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
   each off by default and limited to what its section allows: AGT sign-in (§9.5), Discord
   webhooks (§10.9) and fetching a public list ([§11.2](#112-fetching-a-public-list)).
2. **One operator, one admin.** Each instance has exactly one admin account, created on first run. An app MAY
   also have member accounts (§9.4), which never administer the instance.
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

- **NAME-3** Every app MUST use the same CSRF header: `x-agt-request: 1` (see SEC-5).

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
| API description | OpenAPI 3.1, generated from route schemas (§6) |
| Database | SQLite via `better-sqlite3`, **or** PostgreSQL via `pg` (§7) |
| Config parsing | `yaml` + TypeBox schema |
| Client | React 19 + Vite 8 (`vite` `^8.3`, `@vitejs/plugin-react` `^6.3`) |
| Markdown (if needed) | `react-markdown` + `remark-gfm` only (SEC-12) |
| Captcha (if anonymous writes) | `altcha` (widget) + `altcha-lib` (server) ([§11.1](#111-anonymous-input-and-altcha)) |
| ZIP (backups) | `yazl` (write) + `yauzl` (read) |
| Logging | `pino` (Fastify's logger) to stdout and the log store (§13) |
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
│   ├── listFetch.ts          # (if a fetched list) ListFetcher (§11.2)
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

### 11.2 Fetching a public list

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
- **SEC-15** The container MUST run as the non-root `node` user with `read_only: true`, `tmpfs: /tmp`,
  `security_opt: no-new-privileges:true`, and only the data volume writable. The systemd unit MUST use the
  hardening in [§18.2](#182-local-installation-ubuntu--debian).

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
      limits; validated; failed fetches change nothing; new entries unselected (§11.2).
- [ ] Embed (if any): read-only public page; framable only by `embed.allowedOrigins`; every other response keeps
      SEC-1 and SEC-2 (§11.3).
- [ ] Sessions, CSRF header, no CORS, rate limits, CSP and headers (SEC-1..7).
- [ ] Uploads (if any): readable and referenced only as SEC-9 says; uses recorded; unused uploads expire after 24
      hours; Images tab; members manage their own while `uploads.membersManage` is on (§7.4).
- [ ] Uploads checked by magic bytes, no SVG; ZIPs read safely; Markdown rendered safely; no outbound requests
      except the optional features of SEC-14.
- [ ] ALTCHA + rate limit + moderation on every anonymous write (§11.1), or no anonymous writes.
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
