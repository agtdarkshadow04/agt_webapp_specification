# Changelog

All notable changes to the AGT Web Application Specification. The format follows
[Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/), and the spec is versioned as SPEC-4 describes:
major for a new or stricter MUST, minor for a new SHOULD/MAY or section, patch for clarifications.

Versions before 4.0.0 were developed in the reference implementation's repository
(`agtdarkshadow04/agt_event_calendar`, `docs/agt-webapp-spec.md`); the PR numbers below refer to that repository.

## [9.0.0] - Unreleased

Builds every AGT app on a **shared core** (#132). The code every app has copied until now, with its server, sign-in,
backups, logs, dashboard and look, moves to [`agt_webapp_core`](https://github.com/agtdarkshadow04/agt_webapp_core),
with optional **libraries** beside it (AGT sign-in, Discord, email alerts, the Markdown editor). The spec stays one
document, and each section now says who it is for: app authors, the core and its libraries, or everyone. A major
version (SPEC-4): every app moves to the core, and SQLite and Docker Compose become the only database and
installation.

Adds **alerts** (§25): every app lists the problems its Admin has to act on, such as failing backups, and can send
them by email or to a private Discord channel. Off by default, except in the dashboard.

Standardizes the **shared parts** of the look (UI-19) and the **Markdown editor** (UI-20), so readers and writers find
the same bar, menus, messages, chips and article text in every app.

Standardizes the **header buttons** (UI-17): every AGT app ends its header with the same Account, Bug report and
Settings buttons, in that order, with the same icons, colours, sizes and hover and press motion. Their styles move
into the base stylesheet, so no app can give them another look. A major version (SPEC-4): UI-17 is a new MUST, and
every app changes its header.

Adds a **preferences file** (§17.1): anyone can export their language, time zone, font scale and the app's own
preferences from the Settings dialog, and import the file again in any AGT app, on any browser. A new MUST for every
app.

Adds **automatic snapshots** (§12.4): every instance keeps recent backups of itself in `backupsDir`, taken on a
schedule (on by default), before migrations and before a restore, kept per kind and managed in the Backup & restore
tab. A failed pre-migration snapshot stops startup, so an upgrade never migrates without a way back. A new MUST for
every app.

Lets apps with AGT sign-in turn **local sign-in off** (IAM-13), a new MUST for apps with AGT sign-in and local
members.

Adds **light and automatic themes** (UI-2, #117): every app offers Automatic (the default, following the system),
Dark and Light in the Settings dialog. The base stylesheet carries both palettes, and a small same-origin
`/theme.js` applies a stored choice before the first paint. A new MUST for every app, replacing UI-2's "dark only".

Standardizes the **footer** (UI-18, #118): every public UI ends with the same collapsible bar, a small **AGT Links**
tab at the bottom of the window that opens on the ten standard AGT links, then the app's own links and the copyright
line. Its styles are in the base stylesheet. A new MUST for every app.

Makes **deviations data** (DOC-3, #123): every app lists the rules it does not meet in `docs/agt-deviations.json`,
checked by a test, in place of the prose table in `AGENTS.md`.

Gives **`AGENTS.md` a fixed set of parts** (DOC-2, #125), so an agent finds the same things in the same order
everywhere.

**Converges the server's shape** (SRV-3, SRV-4, SRV-12, #127): every app declares its routes in one table, with the
same `AppContext`, repository folder, `apiRequest()` and `useI18n()`, so an agent who knows one AGT app knows them
all.

Writes **upgrade notes as checklists** (SPEC-8): one group per change, with steps that name the files and symbols
to look for, so an upgrade PR can tick them off.

It also fixes what the spec audit found (#110) and makes every rule state its strength with MUST, MUST NOT,
SHOULD or MAY.

### Added

- **Who each section is for** (#132): a **For** line at the top of every section, and a contents table in §0.
  `rules.json` gives it as `for` and says what each rule `binds`: `app`, `core`, `both` or `removed`. No rule ID or
  section number changed.
- **§1.1 Layers** (LAY-1 to LAY-4): core, libraries and app code; what each holds, and that none depends on one above
  it.
- **§4.1 Using the core** (PKG-1 to PKG-7): one version of the core and its libraries, installed from a GitHub release
  and never edited; `allow-remote=root`; core updates in a PR of their own; the template's files and their check; the
  `security.json` check; the tests the core ships for apps.
- **§4.2 The app's part of the core's rules** (APP-1 to APP-31): what app code still has to do where a core rule needs
  it, each naming its core rules (SPEC-10).
- **SPEC-9, SPEC-10:** a spec version is tagged only with a core release candidate that implements it; a rule that
  binds both is split in two.
- **SPEC-4, the test for a new MUST:** a new or stricter MUST names a concrete case it prevents.
- **§24 The core repository:** CORE-1 to CORE-6 (its tests, one version, packages, security fixes for the current and
  the previous major, what it ships for apps, its licence), connection points (CON-1 to CON-12), an own list of
  migrations for each owner (MIG-1 to MIG-6), and the adoption of an existing database (ADO-1 to ADO-5) with a
  `pre-adoption` snapshot the old version can restore.
- **§25 Alerts** (ALR-1 to ALR-9): conditions with a start and an end, an **Alerts** tab, one message at the start,
  one a day at most while it lasts and one at the end, and no private data in any of them. **§25.2 Email alerts**
  (MAIL-1 to MAIL-5): the optional email library, with the `email.*` settings and `409 email_unavailable`. **DSC-8:**
  Discord may deliver alerts to a private webhook of their own.
- **UI-19 Shared parts:** Notification Bar, quiet icon button, tooltip, Action Bar, menu, chips, Title Bar, contents
  pane and article text, in the base stylesheet, with the new tokens `--info-text`, `--code-text` and `--line-soft`.
- **UI-20 The Markdown editor:** the same in every app and for every role, with plain Markdown and a live preview.
- App registry (§2.1): `webapp-template` (AGT Web App Template), default port 8086.

- **SPEC-8 Upgrade notes:** every major version's upgrade notes are `####` groups, one per change, each a `- [ ]`
  checklist whose steps name the files, symbols, settings or search strings to look for, then `Per app:` with a
  checklist per app; no numbered lists. `scripts/check_spec.py` checks the shape from 9.0.0 on, and the 9.0.0 notes
  follow it.

- **SPEC-7:** upgrades have no deadline. A security fix never waits for a spec upgrade, and the core fixes only its
  current and its previous major version.

- **DOC-3 Deviations file:** `docs/agt-deviations.json` is an app's only list of deviations: `specVersion` and
  `deviations`, each with `rules`, `status` (`permanent` or `to-fix`), `fixIn` (with `to-fix` only, and then
  required), an optional `issue`, `differs`, `reason` and optional `limits`. The PR that changes a deviation updates
  it, a test checks it, and an agent looks a rule up in it before changing its code (#123).

- **SRV-12 Route table:** every `/api/` route is one entry of `apiRoutes` that joins the core's, each
  library's and the app's tables (`server/<area>Routes.ts`). An entry has `method`, `url`, `auth`, `csrf`,
  `writesData`, `audit`, `rateLimit`, `operationId`, `tag`, `summary`, `schema`, `multipart`, `prepare` and
  `handler`; `buildApp()` registers every entry and derives security, the error response, rate limits,
  authentication, CSRF, the data-write barrier and the audit from it. Non-API paths (`/uploads/:name`, `/embed`) are
  entries of `pageRoutes`, and a test checks that nothing else is registered (#127).

- **UI-17 Header buttons:**
  - **Order:** an app's own header buttons come first. The standard buttons always come last, in this order: Account
    (apps with members), Bug report (`site.supportUrl`, new tab), Settings.
  - **Markup:** each button's element, classes, icon, translated accessible name and action. Dialog buttons get
    `aria-haspopup`, `aria-expanded` and `aria-controls`. The signed-in account button has no `aria-label`: its
    name is its visible name and role followed by a visually hidden "Account" (WCAG 2.5.3).
  - **Icons:** the exact SVG of `UserIcon`, `BugIcon` and `SettingsIcon`.
  - **Look and motion:** `--agt-red` icons, no border or background, 1.25 rem icons. The account button shows the
    name and role, hidden at 760 px and below.
    - Every icon turns a full circle and grows on hover, and turns again and shrinks while pressed.
    - The account icon only grows.
    - The settings icon turns half a circle on hover and, while pressed, to a quarter turn anticlockwise of rest.
  - **Tests:** the browser tests check the order, the accessible names and the icon size at every width.
- **Base stylesheet (UI-16):** `.header-actions`, `.header-button`, `.header-button-icon`, `.account-button`,
  `.account-button-text`, `.account-button-name`, `.account-button-role`, `.bug-link` and `.settings-button`, taken
  from the AGT Event Calendar and AGT Dispatch, each scoped under `.header-actions` so an app's generic `.icon` or
  `.site-header a` rules cannot change them. Its SHA-256 in `assets/README.md` changes.
- **UI-2 Themes:**
  - **Choices:** Automatic (`auto`, the default: `prefers-color-scheme`), Dark (`dark`, today's theme) and Light
    (`light`), stored as `theme` in the app's settings object and shared by the public UI and the admin dashboard.
  - **How:** every themed colour is a `light-dark()` pair, `:root` has `color-scheme: light dark`, and
    `data-theme="dark"` or `"light"` on `<html>` fixes the theme. Apps switch themes only through `data-theme`.
  - **No flash:** the new asset `assets/js/theme.js`, copied unmodified to `public/theme.js` and loaded first in the
    `<head>` of `index.html` and `admin.html` with `data-settings-key`, sets `data-theme` from storage before the
    first paint. No inline script (SEC-1). In `embed.html` it reads the `theme` query option instead
    (`data-query-option`), never storage, with `data-theme-map` for an app's own values.
- **UI-1 tokens:** both themes' values, and the new tokens `--heading`, `--label`, `--danger-text`, `--error-text`,
  `--success-text` and `--notice-text`. The light palette is off-white (`--bg` `#f7f3ee`) with `--agt-orange`
  `#9c4500`, `--agt-red` `#d10400` and `--text` `#1c1917`; every text pair is measured in A11Y-1.
- **Base stylesheet (UI-16):** the dark values are unchanged; its hard-coded colours become tokens, `color-mix()`
  tints of tokens or `light-dark()` pairs, and it adds the `data-theme` rules. Its SHA-256 in `assets/README.md`
  changes.
- **UI-18 Footer:**
  - **Content:** the ten standard links (Home, About, Team, Contribute, Galactic Archives, Engage, AGT NAVI, Terms,
    Support on `site.supportUrl`, Copyright) in that order, in new tabs; then, optionally, the app's own links or
    link-styled buttons and one line of its own text (`.footer-note`); then `© {year} Alliance of Galactic
    Travellers`. Nothing before the standard links. None in the admin dashboard or the embed.
  - **Collapsible:** fixed to the bottom of the window, collapsed on every page view (never stored) to a centred **AGT
    Links** tab; opening slides the body up and the tab reads **Close**. The body is `inert` while collapsed, and
    Escape closes it and focuses the tab (while a dialog is open, Escape closes only the dialog). It closes, without
    moving focus, when focus lands in the page outside it, however it was opened, so it never hides the focused
    element (WCAG 2.4.11); opening it never closes it. An in-flow 2.5 rem space keeps the tab off the end of the page.
  - **Markup, icons and tests:** the exact structure and classes, `ChevronUpIcon` and `ChevronDownIcon`, and the
    browser tests.
- **Base stylesheet (UI-16):** the footer classes (`.site-footer`, `.footer-panel`, `.footer-toggle`,
  `.footer-toggle-icon`, `.footer-body`, `.footer-links`, `.footer-link-button`, `.footer-separator`, `.footer-note`,
  `.footer-copyright`), scoped under `.site-footer`, and the tokens `--footer-bg` (`#ffb451` in both themes) and
  `--footer-text` (`#050505`, 11.55:1).
- **IAM-13 Local sign-in off:** apps with AGT sign-in and local members add `iam.localSignIn` (default `true`,
  dashboard-editable). While it is `false` and AGT sign-in is available, the sign-in page shows only the AGT form,
  `POST /api/member/login` answers `403 local_sign_in_disabled` before checking anything, and local sessions are
  deleted (by the settings write that turns it off, at startup, and when presented), so they never come back.
  Whenever AGT sign-in is unavailable, local sign-in works again. Tests and README text come with it.
- **API-6:** `403 local_sign_in_disabled`.

- **§17.1 Preferences file** (PRF-1 to PRF-5):
  - **PRF-1:** **Export preferences** and **Import preferences** in the Settings dialog, for everyone, entirely in
    the browser: no route, and the file is never uploaded.
  - **PRF-2:** the file `agt-preferences-<timestamp>.json`, with `format: "agt-preferences"`, `formatVersion: 1`,
    `createdAt`, the shared keys `locale`, `timeZone` (`"auto"` or `±HH:MM`) and `fontScale` (a number, 1–2), and the
    app's own entry under `apps.<slug>`: its preferences, its user-owned lists, and a signed-in member's server-side
    preferences under `member`.
  - **PRF-3:** apps keep their stored values and convert when they write and read the file.
  - **PRF-4:** import applies each valid value, skips missing, invalid and unknown ones and other apps' entries,
    applies `member` only for a signed-in member through the app's own routes, and says what it skipped. At most
    256 KiB; a newer `formatVersion` is refused.
  - **PRF-5:** unit and browser tests.
- **§12.4 Automatic snapshots** (BAK-13 to BAK-17):
  - **BAK-13:** a snapshot is a BAK-2 archive named `agt-<app>-backup-<kind>-<timestamp>.zip`, of kind `scheduled`,
    `pre-migration`, `pre-adoption`, `pre-restore` or `manual`, taken as a backup is (BAK-8, BAK-9), written whole or
    not at all, with mode `0600` in a `0700` `backupsDir`, and only with enough free space (`backup.auto.minFreeBytes`
    plus the newest snapshot's size); the app never deletes snapshots to make room.
  - **BAK-14:** a job takes a `scheduled` snapshot every `backup.auto.intervalHours` (default 24) while
    `backup.auto.enabled` is on (default `true`); retention keeps the newest `backup.auto.keep*` of each kind (7
    scheduled, 3 of each other kind), never the newest of a kind or the pre-restore backup BAK-11 names; failures
    are server log errors (source `backup`).
  - **BAK-15:** a `pre-migration` snapshot before every startup that migrates an existing database; if it fails, the
    app refuses to start (SRV-8). No setting skips it.
  - **BAK-16:** `GET`, `POST /api/admin/snapshots`, `GET`, `DELETE /api/admin/snapshots/{name}` and
    `POST /api/admin/snapshots/{name}/restore`; the tab lists the snapshots with their total size, **Download**,
    **Restore**, **Delete**, **Take snapshot now**, and a warning when the schedule is failing.
  - **BAK-17:** old `pre-restore-backup-<timestamp>.zip` files keep their names and are never deleted by
    retention.
- **API-6:** `507 insufficient_space`.

- **§0.2 Optional features and the rule index** (#109): a table of the optional features, each with a tag (`uploads`,
  `members`, `iam`, `discord`, `email`, `fetch`, `embed`, `anonymous-writes`) and the sections or rules it covers.
- **SPEC-5 Rule index:** `rules.json`, generated from the spec by `scripts/check_spec.py --write` and checked by CI,
  lists every rule with its section, level, the tags it applies to (or `all`), the lines it spans and a one-line
  summary, and every section with the lines of its introduction. Every app keeps it from its pinned tag at
  `docs/agt-webapp-rules.json`, so agents read only the rules that apply, plus §0 and the introductions of their
  sections and of the sections that contain them. The spec stays normative.
- **SPEC-6 App profile** (#109): every app keeps `docs/agt-app-profile.json` with its slug, its spec version and the
  §0.2 tags of its optional features. With the rule index, an agent lists the rules that apply
  to the app (SPEC-6 shows a `jq` command). `scripts/check_spec.py` checks the example profile.
- App registry (§2.1, NAME-1): `screenshot-scanner` (AGT Screenshot Scanner,
  `agtdarkshadow04/agt_screenshot_scanner`), default port 8085, SQLite.

### Changed

- **DATA-2, STACK-1, §18:** SQLite is the only database engine and Docker Compose the only installation. No app needs
  PostgreSQL, and no instance uses the systemd method. Removed: DATA-11, BAK-6, BAK-12, DEP-6 to DEP-9, and the
  clauses for either in other rules.
- **BAK-4, BAK-10, BAK-11 Restore:** the marker `restore-failed.json` is written before the data is swapped and
  deleted once it is safely on disk, so a restore that a crash or a power cut interrupts can never start as a healthy
  app.
- **BAK-2, BAK-7:** backup format 2 records each owner's schema version in `schemaVersions`. Format 1 still restores.
- **DATA-3, DATA-4, DATA-5:** one list of migrations per owner, recorded in `schema_owners`.
- **MEM-1, MEM-2, MEM-6, MEM-7, MEM-10, IAM-7:** the core's `members` table has `display_name` and `security_level`;
  responses have `displayName`, and the audit log names members by it; AGT sign-in keeps its columns in its own
  `iam_members` table; roles are stored as text without a `CHECK`.
- **CFG-5, CFG-6, SEC-14, Principle 1:** the email settings, and email alerts as a fourth optional outbound request.
- **UI-15, UI-16, UI-2:** the stylesheet, theme loader, logo and fonts come with the core instead of being copied into
  each app.
- **When the spec is silent,** the core decides, at the version the app uses. There is no reference implementation any
  more.
- **REPO-1:** the layout of an app that is built on the core.
- **VER-7, VER-11:** an app's release candidates may be tagged on a development branch that `AGENTS.md` names.
- **A11Y-2, A11Y-3:** `useDialog` takes named options; a tooltip may take the place of `title`.
- **FET-1 to FET-7, EMB-1 to EMB-3, SEC-15:** in §11.2, §11.3 and §18.1 now, with their IDs.

- **DOC-2 AGENTS.md:** these parts, in order: `# Agent guide — <App Name>` (two paragraphs), `## Spec`,
  `## Branches`, `## Commands`, `## Where things live` (top-level folders and entry files, then a link to
  `docs/FILES.md`), `## Conventions and gotchas` (only what the spec does not state) and
  `## Deviations from the AGT web app spec` (one link, DOC-3). The exact headings, a size of at most
  12,288 bytes and the file map `docs/FILES.md` are SHOULDs (#125).

- **DOC-2, SPEC-2, SPEC-3, §0, §23:** the Deviations section of `AGENTS.md` is one link to the deviations file
  (DOC-3); unmet SHOULDs and the reference implementation's gaps go there too, and the upgrade PR lists unimplemented
  rules as `to-fix` entries and updates the file's `specVersion`.

- **SRV-3 AppContext:** exactly `config`, `configFile`, `db`, `logs`, `operations`, `setupPassword`, `version` and
  `secrets` (the app's other secrets, `AGT_<APP>_IAM_API_KEY` as `secrets.iamApiKey`), all `readonly`, plus the app's
  own services (#127).
- **SRV-4 Repository:** all SQL in `server/repository/*.ts`, one module per area, from the start; no single
  `repository.ts` (#127).
- **BAK-8, LOG-11, TEST-4:** `writesData` and `audit` are route table fields (SRV-12), not `config: { … }` route
  options (#127).
- **FE-2:** `apiRequest(path, { method, json, formData, signal })` and `apiFetch()` for downloads; `ApiError` has
  `status`, `error`, `message`, `fields` and `params` (#127).
- **I18N-2:** components read strings through `useI18n()` (`src/components/I18n.tsx`), admin components through
  `useAdminI18n()` (`src/admin/context.ts`) (#127).

- **UI-7:** the header's right side is UI-17's header buttons, which replace the "row of round icon buttons", and
  the brand lockup links to the app's home view.
- **UI-11:** the header button icons have their own transitions (UI-17).
- **MEM-8:** the account button is UI-17's.
- **I18N-4:** the Settings dialog offers **Export preferences** and **Import preferences** (PRF-1), and the 39 fixed
  time zone offsets are listed, so every app offers the same ones.
- **TEST-6, §23:** the browser tests and the checklist cover the preferences file.
- **§15, UI-1, UI-4:** the AGT look has a dark and a light theme. Headings use `--heading` instead of `#fff`;
  component CSS writes a tint of a token with `color-mix()` and any other colour as a `light-dark()` pair, so every
  colour follows the theme. `#fff` stays only for text on `--agt-red-orange`. A colour that comes from data is never a
  text colour, only a swatch, border or tint of at most 15% beside `--text`.
- **UI-10, UI-11:** the footer sets its own focus outline and selection colours (UI-10's are its own colours in the
  dark theme) and its 0.3 s slide (UI-11).
- **UI-7, UI-16, A11Y-1, TEST-6, §23:** the layout ends with the UI-18 footer; the base stylesheet holds it; the
  footer's colour pair is measured; the browser tests and the checklist cover it.
- **UI-17:** the account button's name is in `--heading` (white in the dark theme), following UI-4.
- **UI-10:** the selection colour is white on `--agt-orange` in the light theme (near-black stays in the dark).
- **UI-15, UI-16:** the theme loader is an asset; the base stylesheet holds both themes.
- **A11Y-1:** WCAG 2.2 AA in both themes; the contrast table gives both themes' values and the new text tokens.
- **I18N-4:** the Settings dialog offers the theme, and an admin preferences dialog offers the same choice.
- **PRF-2, PRF-3, PRF-4:** `theme` is a fourth shared key of the preferences file, applied at once on import.
- **EMB-1:** the embed's `theme` option takes `auto` (the default), `dark` and `light`, set as `data-theme` before
  the first paint by `/theme.js`, loaded first in `embed.html` with `data-query-option="theme"`. Apps may add values
  of their own, which `data-theme-map` maps to one of the three, keeping the extra value in their own attribute.
- **FE-1:** two `theme-color` metas, light and dark, and `/theme.js` first in `index.html`, `admin.html` and
  `embed.html`.
- **TEST-6, §23:** axe runs on every page and dialog in both themes, and the browser tests check the theme choice
  and that `/theme.js` applies it without the app's bundle.
- **BAK-4:** step 3's pre-restore backup is the `pre-restore` snapshot `agt-<app>-backup-pre-restore-<timestamp>.zip`,
  kept by BAK-14's retention instead of forever; a restore without the free space for it stops with
  `507 insufficient_space` before changing anything.
- **BAK-11:** the recovery session may also list, download and restore snapshots (BAK-16), so the pre-restore
  snapshot can be restored from the tab after a failed rollback.
- **BAK-1, BAK-2, DATA-4, SRV-8:** point to the snapshots and the pre-migration snapshot.
- **CFG-5, CFG-6:** the `backup.auto.*` settings.
- **UPL-7:** a take-down deletes the snapshots that hold the file, from the Backup & restore tab.
- **DOC-1, TEST-4, §23:** the README, tests and checklist cover the snapshots.
- **IAM-1, IAM-10, CFG-5, CFG-6, CFG-10, MEM-6:** `iam.localSignIn` and the public settings' `iam.localSignIn`; the
  sign-in page shows only the AGT form while local sign-in is off (IAM-13).
- **IAM-11, IAM-12, §23:** the tests, README and checklist cover IAM-13.
- **STACK-1:** TypeScript `~7.1` (was `~7.0`, which cannot reach the current minor that STACK-5 asks for, #110).
- **REPO-1, AUTH-9:** the one `onRequest` hook that checks sessions and the CSRF header lives in
  `server/authentication.ts`, a new file in the layout; `session.ts` holds only the cookie sessions (#110).
- **Wording (§0 to §8):** every rule states its strength with MUST, MUST NOT, SHOULD or MAY (#110). No rule's meaning
  changes. Reworded: SPEC-1 to SPEC-3, NAME-3, STACK-3, STACK-4, SRV-1, SRV-3, SRV-5, SRV-7 to SRV-10, API-1, API-2,
  API-4 to API-7, API-9, API-11, DATA-1 to DATA-3, DATA-5 to DATA-11, UPL-1 to UPL-8, CFG-1, CFG-2, CFG-4, CFG-5,
  CFG-7, CFG-9 and CFG-10. STACK-5 and STACK-6 stay SHOULDs.
- **Wording (§9):** every rule in §9 states its strength the same way (#110). No rule's meaning changes. Reworded:
  AUTH-1 to AUTH-9, MEM-1 to MEM-11 and IAM-1 to IAM-13.
- **Wording (§10 to §13):** every rule in §10 to §13 states its strength the same way (#110). No rule's meaning
  changes. Reworded: SEC-1 to SEC-15, DSC-1 to DSC-7, FET-1 to FET-7, EMB-1 to EMB-3, ALT-1 to ALT-5, BAK-2 to
  BAK-17 and LOG-1 to LOG-23. BAK-1 already stated its strength.
- **Wording (§14 to §23):** every rule in §14 to §23 states its strength the same way (#110). No rule's meaning
  changes. Reworded: FE-1 to FE-8, UI-1 to UI-11, UI-13 to UI-15, UI-17, A11Y-1 to A11Y-6, I18N-1 to I18N-6, PRF-1 to
  PRF-5, DEP-1 to DEP-10, TEST-1, TEST-3 to TEST-5, TEST-8, DOC-1, DOC-2, VER-1 to VER-13 and WF-1 to WF-5. UI-12,
  UI-16, TEST-2, TEST-6, TEST-7 and TEST-9 already stated their strength.
- **SPEC-3, REPO-1:** a spec upgrade also replaces `docs/agt-webapp-rules.json`, updates `specVersion` in
  `docs/agt-app-profile.json` and checks its `features` against the new §0.2 table; the layout shows both files under
  `docs/`.
- **DOC-2:** `AGENTS.md` also links the rule index and the profile and says to use them to find the rules that apply.
- **SPEC-4:** states its strength the same way, names the files a spec PR may change with the spec (`rules.json`,
  `README.md`, `CHANGELOG.md`, `AGENTS.md`, `assets/`, `scripts/`, `.github/`), and says how a removed rule is
  marked: it keeps its ID, followed by `*Removed in X.Y.Z: <reason>.*` in place of its text.
- **DATA-2, BAK-2, DOC-1, VER-9:** a lowercase "must" or "should" that bound nothing is reworded, so rule text uses
  only the keywords.
- **§18, TEST-8:** Ubuntu 26.04 LTS is a supported host, next to Ubuntu 24.04 LTS and Debian 12 and 13 (#110).
- **`scripts/check_spec.py`** also checks (#110): every requirement ID that `CHANGELOG.md` and `README.md` cite is
  defined; no ID of the previous release tag is gone; every rule has a MUST, SHOULD or MAY, a rule with no MUST has
  more than one keyword unless listed as needing only one, and rule text has no lowercase "must" or "should"; every
  `NNN code` the spec names is a row of the API-6 status table; and every `config.yaml` key it names in a known group
  is in CFG-5 or CFG-6. CI fetches the tags for the comparison.
- **SRV-8:** a failed `listen()` (for example, a port in use) refuses startup with one line, like the other cases.

### Fixed

From the 9.0.0 audit (#110):

- **§0:** the placeholders are a slug in three forms plus a display name.
- **SRV-3:** `AppContext` holds *at least* the fields it lists.
- **SRV-8:** lists every refusal other rules send to it (BAK-11, DSC-1, EMB-2).
- **API-4:** the JSON rule covers requests and responses with a body, except file uploads and routes that return a
  file (images, backups, log exports).
- **UPL-6:** the hook audits every non-GET route of §7.4, including the optional `PUT /api/admin/images/{id}`.
- **SEC-7:** the captcha challenge limit is fixed; CFG-5 has no key for it.
- **CFG-5:** the example no longer suggests that `site.publicUrl` can be set in the dashboard.
- **DEP-4:** the `.env.example` template lists the Discord webhook URLs (DSC-1), as CFG-2 requires of every app
  secret.
- **MEM-7, MEM-11, IAM-7, IAM-13:** what ends a member's access is MEM-7, not AUTH-4, which only covers the Admin's
  own password change. The apps' `AGENTS.md` files that cite AUTH-4 for members can cite MEM-7 instead.
- **MEM-2:** a level the Admin changes ends *all* of the member's sessions (MEM-7); a level AGT IAM changes at sign-in
  ends the *other* sessions (IAM-7). MEM-2 said "other" for both.
- **AUTH-8:** says that Admin sessions are never remembered or renewed, which MEM-11 cited it for.
- **TEST-4:** the image-delete race refuses the other write with `400 validation_failed` and field code
  `not_allowed`, as UPL-2 and SEC-9 say, not `400 not_allowed`.
- **LOG-7:** the `source` list includes `auth` (AUTH-2, IAM-5) and `security` (SEC-4), which those rules use.
- **§13:** the audit log holds events caused by an admin, a member or an anonymous visitor; members were missing.
- **ALT-4, LOG-10:** an anonymous submitter's identifier is their Traveller Name, as §9.5 calls it.
- **BAK-4:** the SQLite set-aside example is `agt-event-calendar.sqlite.restore-old-…` (the CFG-5 name), not the
  Event Calendar's own legacy file name.
- **SEC-14:** "README must say" is now a MUST.
- **UI-1:** component CSS uses tokens instead of raw colours, except `#fff` for headings (UI-4) and for text on
  `--agt-red-orange` (A11Y-1), which no token holds.
- **UI-3:** the fallback font stack MUST render Thai, Chinese, Hindi and Japanese; it said "must".

### Upgrade notes

Each group below is one change: work through its checklist in the upgrade PR (SPEC-3), then the app's own items under
**Per app**. Start with the core: most of the other changes come with it, and the groups after it say only what is
left for the app.

#### Moving to the core (§1.1, §4, §24, PKG-1 to PKG-7, ADO-1 to ADO-5): every app

- [ ] Install the core and the libraries for the app's features from one release of `agt_webapp_core` (PKG-1), and add
      `allow-remote=root` to `.npmrc` (PKG-3).
- [ ] Take `Dockerfile`, `docker-compose.yml`, `index.html`, `admin.html`, `.github/workflows/ci.yml` and the other
  files the template lists from `agt_webapp_template`, and add the file check and the `security.json` check to CI
  (PKG-5, PKG-6).
- [ ] Write the app's definition in `server/definition.ts` (CON-1) and reduce `server/index.ts` to starting the core
  with it (APP-1).
- [ ] Delete the app's copies of what the core does: `server/app.ts`, `config.ts`, `context.ts`, `authentication.ts`,
  `session.ts`, `passwords.ts`, `backup.ts`, `zip.ts`, `logs.ts`, `audit.ts`, `dataWrite.ts`, `images.ts`, `iam.ts`,
  `discord.ts` and their routes; `src/lib/client.ts`, `src/components/useDialog.ts`, `Icons.tsx`, the settings and
  account dialogs, the shared admin panels, and their tests. Keep what only this app does, as options or app code
  (LAY-3).
- [ ] Turn the app's routes into `<area>Routes` tables (APP-2, SRV-12): search for `app.get(`, `app.post(`,
  `app.route(` and `config: { writesData`.
- [ ] Move the app's SQL to `server/repository/<area>.ts` (APP-6), and rename its tables to `app_<name>` in the
  adoption step (MIG-2).
- [ ] If members can sign in with an email address (AGT Knowledge Base), keep the address in a table of the app's and
  give the core a lookup and a field for it (CON-12, MEM-3).
- [ ] Write the log store's adoption step and its tests (ADO-5), and keep `server/migrations/logs/` for it: audit
  entries and the IP-hash key stay.
- [ ] Write the adoption step and its tests (ADO-1, ADO-2, ADO-4): the old list stays, and what the app stored in
  extra columns of members or uploads moves to tables of its own.
- [ ] Run the tests the core ships for apps in `npm run check` (PKG-7).
- [ ] Give the app's own upgrade notes the ADO-3 steps for going back, and tell operators to copy `config.yaml` before
  they edit it. The upgrade needs the free space of one more backup.
- [ ] Test the upgrade on a copy of real data, on a machine of the operator's. Such a copy never goes into a
  repository, an issue, CI or a cloud session: it holds accounts and password hashes.

The app gets a major release (VER-3): its database, its backups and its installation change for operators. Work on a
development branch and try release candidates on test instances only (VER-7).

Per app:

- **AGT Knowledge Base:** the first app to move, from its 3.x releases to 4.0.0.
  - [ ] It has only a PostgreSQL database, so it has nothing to adopt: start a new SQLite database with a `core`,
    library and `app` list, and restore the backup that its last PostgreSQL release, 3.2.0, exports in the new format.
  - [ ] Replace the visual editor (`RichMarkdownEditor.tsx`, `ImageDialog.tsx`, `@mdxeditor/editor`) with the editor
    library (UI-20), and delete its STACK-3 deviation.
- **AGT Dispatch:**
  - [ ] Replace its editor the same way, and delete its deviation. **Submit for review** goes in the Title Bar.
  - [ ] Hand its Discord outbox over to the library in the adoption step.
- **AGT Event Calendar:**
  - [ ] Keep its own features as app code: the Amplify migration and ALTCHA (§11.1).
  - [ ] Take the standard names (NAME-2, CFG-2, CFG-5) and delete their rows from its deviations: the database file
    `agt-event-calendar.sqlite`, the Compose service `event-calendar`, the volume `event-calendar-data`, the cookie
    `agt_event_calendar_session` and the variables `AGT_EVENT_CALENDAR_*`. The backup limits move from `migration.*` to
    `backup.*`.
  - [ ] Deprecate the old variables and keys in a 3.x minor release first, which accepts both names (VER-10).
  - [ ] In the adoption step, rename the `settings` rows of the three limits to `backup.*`: an Admin can have saved them
    in the dashboard, and then the backup holds them under the old names.
  - [ ] Remove `altcha.hmacKey` from the `config.yaml` schema, and its SEC-8 row from the deviations.
  - [ ] Its operators move with a backup to a new installation. This replaces two of the steps above: the log store's
    adoption (ADO-5), because the logs start fresh, and the ADO-3 steps for going back, because a new installation has
    no `pre-adoption` snapshot. Keep the main database's adoption step, which the restore runs (ADO-1), and list APP-29
    as a permanent deviation for the two parts (DOC-3).
  - [ ] Give operators these steps in the app's upgrade notes, in this order:
    - Keep copies of `.env` and `config.yaml`. Export the audit log if it is still needed: a backup has no logs.
    - Make a backup and download it, then stop the old installation at once, **before** checking out the new tag:
      `docker compose down`, or `sudo systemctl stop agt-event-calendar`. Whatever is submitted after the backup is lost, and
      the new version cannot start while the old one holds the port.
    - Check out the new tag. In `.env`, use the new names and set a new `AGT_EVENT_CALENDAR_SETUP_PASSWORD`. In
      `config.yaml`, rename `migration.*` to `backup.*`, delete `altcha.hmacKey` and the `storage` group (its paths
      belong to the old installation), and raise `backup.maxZipBytes` if the backup is larger than 200 MB (and the
      other two limits to match).
    - Start the new version, create a temporary Admin at `/admin` and restore the backup, which brings back the real
      Admin. Then remove the setup password and restart.
    - To go back: stop the new version, check out the old tag, put back the copies of `.env` and `config.yaml`, and
      start the old version, which still has its data in the volume `calendar-data` (or in
      `/var/lib/agt-event-calendar`). Changes made since the backup are lost.
    - Delete the old data only once the new installation is checked and its logs are no longer needed.
- **AGT Galactic Trivia:**
  - [ ] Keep its CSV import as app code.
- **HTF Operations Log:**
  - [ ] Hand its Discord outbox, `log_announcements`, over to the library in the adoption step, with the status and
    attempts of every message, so nothing is announced twice. `first_published_at` stays with the app's logs.
  - [ ] Keep the HTF theme as a permanent deviation: `src/htf-theme.css` comes right after the core's stylesheet.
    Check it against the new parts of UI-19 in both themes.
- **AGT Screenshot Scanner:**
  - [ ] Nothing of its code goes into the core, because it is AGPL (CORE-6). It is experimental, so it can move later.

#### PostgreSQL and systemd (DATA-2, §18): apps that offer either

- [ ] Delete `deploy/agt-<app>.service`, the README's **Local installation** section and the `local-install` CI job.
- [ ] Tell operators in the app's upgrade notes how to move from the systemd service to Docker Compose: a backup from
  the old installation, restored in the new one.

Per app:

- **AGT Knowledge Base:**
  - [ ] Delete `deploy/postgres-init/`, `.env.db.example`, the `db` service and the `database.*` settings, and drop
    `pg` and its tests.

#### Alerts (§25, APP-17): every app

- [ ] Declare the alerts the app's own jobs and features need (APP-17). The core brings its own.
- [ ] Add the README's text about alerts and an outside monitor on `/api/health` (ALR-8, DOC-1).
- [ ] With the email library, add the `email.*` group to `config.example.yaml`, `AGT_<APP>_SMTP_PASSWORD` to
  `.env.example` and the README's **Email alerts** section (MAIL-1).

#### Shared parts (UI-19, UI-20): every app

- [ ] Show page-level messages in the core's Notification Bar instead of the app's own notes and toasts.
- [ ] Use the core's Action Bar, menu, chips, Title Bar, contents pane and article text where the app has such a
  thing, and delete its own rules for them from `src/styles.css`.

#### Spec files (SPEC-2, SPEC-3, SPEC-5, SPEC-6): every app

- [ ] Replace `docs/agt-webapp-spec.md` with `agt-webapp-spec.md` from the `v9.0.0` tag, byte-identical, and update
  its SHA-256 where the app checks it (`server/test/spec.test.ts`) (SPEC-2).
- [ ] Add `docs/agt-webapp-rules.json`: `rules.json` from the `v9.0.0` tag, byte-identical, kept so by
  `.gitattributes` like the pinned copy (SPEC-5).
- [ ] Add `docs/agt-app-profile.json` with `app` (the slug, NAME-1), `specVersion` `"9.0.0"` and `features`: the §0.2
  tags the app has, sorted (SPEC-6).
- [ ] Update the spec version and tag in `AGENTS.md`, and name the core version (SPEC-3, DOC-2).

#### AGENTS.md parts (DOC-2): every app

- [ ] Give `AGENTS.md` DOC-2's parts in their order, with links to `docs/agt-webapp-spec.md`,
  `docs/agt-webapp-rules.json`, `docs/agt-app-profile.json` and `docs/agt-deviations.json` in `## Spec`.
- [ ] Cut every bullet that restates a rule to its rule ID, and drop what described code that is now the core's.

#### Deviations file (DOC-3): every app

- [ ] Move each row of the `## Deviations from the AGT web app spec` table in `AGENTS.md` to
      `docs/agt-deviations.json`: the rule IDs into `rules`; "to fix" rows as `to-fix` with the release that removes
      them in `fixIn`, the others as `permanent`; the "What differs" column into `differs` and the "Why" column into
      `reason`, with any limits and tests in `limits`.
- [ ] List only the rules each row breaks, never every rule of a section it names; for text without an ID (a
      principle, a section's introduction) use the section, as `"§1"`, and drop references to §23, which only
      restates rules.
- [ ] Split a row fixed over several releases into one entry per release, each with its own `differs` and `fixIn`.
- [ ] Delete a row that 9.0.0 covers.
- [ ] Replace the table with one line linking `docs/agt-deviations.json`, and add any unmet SHOULD that `AGENTS.md`
      mentions elsewhere.
- [ ] List every 9.0.0 rule the upgrade PR does not implement as a `to-fix` entry, and set `specVersion` to
      `"9.0.0"` (SPEC-3).
- [ ] Add a server test that checks the file (DOC-3: keys and types, `fixIn`, `specVersion`, rule IDs and sections
      against `docs/agt-webapp-rules.json`).

Per app:

- **AGT Knowledge Base:**
  - [ ] Its MEM-6 row, "To fix (3.1.0 and 4.0.0)", becomes two entries, one per release.
- **HTF Operations Log:**
  - [ ] Its Discord row (Principle 1, SEC-14) goes: §10.9 covers it.
- **AGT Screenshot Scanner:**
  - [ ] It has no deviations: write `{ "specVersion": "9.0.0", "deviations": [] }`.

#### Header (UI-17, APP-22): every app

- [ ] Give the core's layout only the app's own header buttons (`.header-button`), and remove the app's header and its
  rules from `src/styles.css`.
- [ ] Keep the app's browser test of its header (TEST-6).
- [ ] Set `typescript` to `~7.1` in `package.json` and run `npm install` (STACK-1).

Per app:

- **AGT Knowledge Base and AGT Galactic Trivia:** they get the **Bug report** button. Their footer's support link goes
  with the footer below.
  - [ ] Replace the round `.button-icon` header buttons and the Knowledge Base's identity badge.

#### Local sign-in switch (IAM-13): apps with AGT sign-in and local members

- [ ] Add `iam.localSignIn` to `config.example.yaml` and the IAM-12 text about it to the README. The core and the AGT
  sign-in library bring the setting, the sign-in page, the notes, their strings and their tests.

The default keeps today's behaviour, so an app can ship this in a minor release.

#### Preferences file (§17.1, PRF-1 to PRF-5): every app

- [ ] Declare the app's own preferences and their validator (APP-26), and convert the values an earlier version stored
  in the browser. The core brings the dialog, the shared preferences, the export and the import.
- [ ] Declare any older settings export the app wrote, so its files still import (PRF-4 rule 1), with a test.
- [ ] List the fields of the app's entry in the README.

Per app:

- **AGT Knowledge Base and AGT Galactic Trivia:** they store the language as `language`, the font scale as `'1'` to
  `'2'` and the time zone as `auto` or `±HH:MM` (`src/lib/preferences.ts`).
  - [ ] Convert `language` and the font scale, and add the offset `+13:45` to `TIME_ZONE_OFFSETS` (I18N-4).
  - [ ] Knowledge Base: the entry holds `searchResults` and `allowDownloads`.
  - [ ] Trivia: the entry holds `member.leaderboardOptIn` for a signed-in member, applied through
        `PUT /api/member/preferences`.
- **AGT Event Calendar, AGT Dispatch, HTF Operations Log:** they store `locale`, the font scale as `'1x'` to `'2x'`
  and the time zone as `Auto` or `UTC±HH:MM` (`src/lib/settings.ts`).
  - [ ] Convert the font scale and the time zone, and add the zero offset (`UTC+00:00`) to `UTC_OFFSETS` (I18N-4).
  - [ ] Replace the raw settings export (`exportSettings()`, `parseSettingsJson()`) with PRF-2's, and keep importing
        the old files (PRF-4 rule 1).
  - [ ] Calendar: the entry holds `anthem` and `bookmarks`; its bookmarks CSV in the Bookmarks dialog stays.
- **AGT Screenshot Scanner:** it stores only `locale` and the font scale (`'1x'` to `'2x'`) and has no time zone
  setting.
  - [ ] Convert the font scale; its export has no `timeZone` and its import ignores one (PRF-2, PRF-4).
  - [ ] Replace its existing export and import as above.

#### Automatic snapshots (§12.4, BAK-13 to BAK-17): every app

- [ ] Add the `backup.auto.*` settings to `config.example.yaml`. The core brings the rest.
- [ ] Tell operators, in the app's own upgrade notes (VER-9):
  - the first scheduled snapshot is taken soon after the upgrade, and each one is a full backup, uploads included:
    check the free space of `backupsDir` and lower the `keep` settings if needed;
  - from now on a startup that migrates first takes a pre-migration snapshot, and does not start without one;
  - old `pre-restore-backup-*.zip` files stay until they delete them (BAK-17).
- [ ] Update the README (DOC-1).

#### Themes (UI-2): every app

- [ ] Import the core's stylesheet first in `src/styles.css`, and delete `src/agt-base.css` and the copied logo, fonts
  and licence files from `public/` (UI-15, UI-16).
- [ ] Load `/theme.js` first in `index.html` and `admin.html` with the app's settings key, and in `embed.html` with
      `data-query-option="theme"` (EMB-1). The template's pages do.
- [ ] Replace `#fff` headings with `var(--heading)` and every raw colour in the app's CSS and inline styles with a
      token, a `color-mix()` tint of one or a `light-dark()` pair, and show colours that come from data only as a
      swatch, border or light tint beside `--text` (UI-1). Search for `#`, `rgb(` and `rgba(` in `src/**/*.css`,
      `src/**/*.ts` and `src/**/*.tsx`.
- [ ] Run axe on the app's own pages in both themes (TEST-6).

The dark theme looks as before, so for an app this is a minor release (VER-4).

Per app:

- **AGT Dispatch:** embed codes made before keep working, but ones without `theme` now follow the viewer's system.
  - [ ] Make the embed's `theme` take `auto`, `dark`, `light` and its own `transparent` (EMB-1): add `auto` and
        `light` to `EMBED_THEMES` in `src/lib/embed.ts`, make `embedOptions()` fall back to `auto` instead of `dark`,
        and make `embedQuery()` leave `theme` out when it is `auto`, not `dark`.
  - [ ] Offer the new values in the Embed headlines dialog (`src/components/EmbedDialog.tsx`, `THEME_LABELS`), with
        their strings in every locale.
  - [ ] Load `/theme.js` first in `embed.html` with
        `data-query-option="theme" data-theme-map="transparent=dark"`, so `transparent` gets `data-theme="dark"` and
        the dark theme's colours before the first paint; `src/embed/main.tsx` keeps setting `data-embed-theme`.
- **AGT Knowledge Base:**
  - [ ] `TagChip.tsx` uses a tag's stored colour as the text and border colour through an inline style; the default
        `#FFB451` is 1.74:1 on the light `--surface`. Show the tag's name in `--text`, with its colour as a swatch,
        border or tint of at most 15% (UI-1).
- **HTF Operations Log:**
  - [ ] Its theme deviation in `src/htf-theme.css` redefines the accent tokens with single values: give each a
        `light-dark()` pair with light teal values measured against the light surfaces, keep `--htf-danger` and
        `--htf-magenta` readable in both, and update its entry in `docs/agt-deviations.json`.

#### Footer (UI-18): every app

- [ ] Give the core's layout the app's own footer links and its one line of text, and remove the app's footer and its
  rules from `src/styles.css`. The core brings the standard links, the tab, the strings and the tests.
A visible UI change with no API or configuration change: a minor release for an app (VER-4).

Per app:

- **AGT Dispatch:**
  - [ ] Keep its Atom feed link as its own link (same tab), and make **Embed headlines** a `footer-link-button`.
- **HTF Operations Log:**
  - [ ] Its "A subgroup of the Alliance of Galactic Travellers" and "Maintained by" go in the one `.footer-note`.
  - [ ] Optionally, redefine `--footer-bg` and `--footer-text` with the HTF colours in its theme deviation, at 4.5:1
    or more.
- **AGT Screenshot Scanner:**
  - [ ] Its licence notice goes in the `.footer-note`.

## [8.1.0] - 2026-12-08

Adds three **optional features** that the spec ruled out until now, each off by default and limited to what its
section allows: **Discord webhooks** (§10.9), **fetching a public list** (§10.10) and an **embed page** that other
sites may frame (§10.11). Registers **AGT Dispatch** (`dispatch`, port 8084), the first app to use all three. A
minor version (SPEC-4): the MUSTs bind only apps that offer the features, and a default install still makes no
outbound request and cannot be framed. The one app that already posts to Discord, the HTF Operations Log, meets
§10.9 as it is.

### Added

- **§10.9 Discord webhooks** (DSC-1 to DSC-7), modelled on the HTF Operations Log's Discord announcements:
  - **DSC-1:** each webhook's URL is the secret `AGT_<APP>_DISCORD_<NAME>_WEBHOOK_URL` (or
    `AGT_<APP>_DISCORD_WEBHOOK_URL` for a single webhook), checked at startup (Discord hosts and the webhook path
    only; `canary.` and `ptb.` hosts refused); `discord.<name>.enabled` (or `discord.enabled`), default `false`;
    `discord.timeoutSeconds`; a webhook is available only with `site.publicUrl`.
  - **DSC-2:** one `DiscordClient` in `server/discord.ts`: no redirects, a timeout, a 64 KiB answer limit, reason
    codes only.
  - **DSC-3:** messages hold only what a visitor may read; staff messages about restricted content hold only
    metadata and a link; `allowed_mentions: { parse: [] }`; absolute links on `site.publicUrl`.
  - **DSC-4:** an outbox written in the event's data write and sent by a job outside it; at most 5 sends in all,
    the first included (`rate_limited` counts unless the app leaves it out), with backoff and Discord's
    `retry_after`; checked again before sending; a restore marks pending messages `failed` (`restored`).
  - **DSC-5:** `GET /api/admin/discord` (one status object per webhook, or the object itself with one webhook) and
    `POST /api/admin/discord/test`, with `409 discord_unavailable`.
  - **DSC-6, DSC-7:** logging (source `discord`) and tests against a fake Discord.
- **§10.10 Fetching a public list** (FET-1 to FET-7): `<list>.sourceUrl` (`https://`, config file only; empty
  turns fetching off), `<list>.timeoutSeconds`, `<list>.maxBytes` and the dashboard setting
  `<list>.syncIntervalHours` (default `0`, only when the Admin asks); one `ListFetcher` in `server/listFetch.ts`
  (one `GET`, no credentials, no redirects, limits), called before the data write and outside the write lock;
  parsed and validated as data; applied in one data write, a failed fetch changing no entry (its status is
  recorded in a short write of its own); new entries not offered and changed entries held until the Admin accepts
  them, and nothing deleted; `POST /api/admin/<list>/sync` with `409 fetch_unavailable` and `409 fetch_running`;
  logging (source `fetch`) and tests against a fake server.
- **§10.11 Embeds** (EMB-1 to EMB-3): a read-only page of public content at exactly `/embed` (`embed.html`, a
  third Vite entry, never served as `/embed.html` or `/embed/`), framable only by the origins in
  `embed.allowedOrigins` (config file only, default `[]`, `*.` subdomain patterns and `*`). Only that HTML document
  changes `frame-ancestors` and drops `X-Frame-Options`.
- **§2.1:** the registry row for AGT Dispatch (`dispatch`, `agtdarkshadow04/agt_dispatch`, port 8084, SQLite).
- **CFG-5:** `site.publicUrl` (unset by default, config file only), the address visitors use, for links built
  outside a request; CFG-10 MAY return it as `publicUrl`.

### Changed

- **Principle 1, SEC-14:** the outbound requests allowed are AGT sign-in, Discord webhooks and a fetched public list,
  each optional and off by default.
- **SEC-1, SEC-2:** the embed page's HTML document is the one exception, under EMB-2.
- **CFG-2, CFG-5, CFG-6, SEC-8:** the Discord, list and embed keys and secrets.
- **API-6:** `discord_unavailable`, `fetch_unavailable`, `fetch_running`.
- **FE-1, SRV-9, §4:** `embed.html` and `src/embed/`, `GET /embed`, `server/discord.ts`, `server/listFetch.ts`;
  the admin bundle is never imported by the embed entry either.
- **IAM-2:** `IamClient` is no longer the only outbound client.
- **LOG-7:** the server log sources `discord` and `fetch`.
- **UI-8:** where a fetched list's tab and a **Discord** tab go.
- **DOC-1, §19.1 and §23:** the README sections, tests and checklist items of the three features.

### Upgrade notes

- Nothing to change for apps without these features: move the pinned copy as SPEC-3 describes.
- **HTF Operations Log:** its Discord announcements already meet §10.9 with its current names
  (`AGT_HTF_OPERATIONS_LOG_DISCORD_WEBHOOK_URL`, `discord.enabled`, `site.publicUrl` in `config.yaml`), its
  status and test routes, its 5 sends with `rate_limited` counted, and its restore marking pending announcements
  `failed` (`restored`). Moving to 8.1.0 deletes its Principle 1/SEC-14 deviation row.

## [8.0.0] - 2026-12-07

Standardizes the **management of uploaded files** (§7.4): apps that store uploads get an **Images** tab, unused
uploads expire after 24 hours, and members who upload can manage their own images. SEC-9 now says who may read an
upload, in place of "visible only to the admin". A major version (SPEC-4): uploads are a feature apps already offer,
and the new rules are MUSTs. An app without uploads needs no change.

### Added

- **§7.4 Uploaded files** (UPL-1 to UPL-8), for every app that stores uploads:
  - **UPL-1:** each upload records `uploader_type`, its uploader and `unused_since`.
  - **UPL-2:** the app records which content uses each upload, in the content write's transaction. Revisions,
    drafts and restorable deleted content count as uses. Deletes of unused uploads check the condition in the
    `DELETE` itself, so they cannot race a write that adds a use (BAK-12).
  - **UPL-3:** an hourly job deletes uploads unused for more than 24 hours, and MAY delete stray files no row
    names. It is a data write (BAK-8) and logs to the server log with source `uploads`.
  - **UPL-4:** the **Images** tab and `/api/admin/images` (list, summary, file, delete, clean-up). Deleting an image
    never rewrites stored Markdown. Admin previews of content map upload URLs to the admin file route, on top of the
    SEC-12 `urlTransform`. An app MAY add an Admin upload and a replace route.
  - **UPL-5:** members' **My images** page and `/api/member/images`, switched by the new dashboard setting
    `uploads.membersManage` (default `true`). A member may delete an image that is used only in content they
    created, locking the upload row first. New error codes `409 image_in_use` and `403 member_images_closed`.
  - **UPL-6:** only the routes' writes are audited, and what their `details` hold.
  - **UPL-7:** the README says that deleted images stay in older backups, and what a take-down needs.
  - **UPL-8:** upgrading starts the 24 hours at the upgrade.

### Changed

- **SEC-9:** an upload is readable by whoever may read content that uses it, by its uploader if a member, and by
  the Admin through admin routes only; everyone else gets `404 not_found`. A content write may reference only
  uploads its writer can read (`400 validation_failed`, `not_allowed`). This replaces "images attached to
  unpublished content are visible only to the admin", which apps with members could not follow.
- **MEM-5, API-11:** a fourth route mode, `auth: 'viewer'`, for reads that show a signed-in member more (the image
  route): it reads the member cookie if present, never requires it and never reads the Admin cookie. Its
  `security` is `[{}, { memberSessionCookie: [] }]`.
- **DATA-9:** points to UPL-1.
- **API-6:** lists `image_in_use` and `member_images_closed`.
- **CFG-5, CFG-6, CFG-10:** `uploads.membersManage`.
- **MEM-8:** the account menu links to **My images**.
- **LOG-7:** the server log source `uploads`.
- **UI-8:** the **Images** tab comes after the resource tabs and the Moderation queue, before Members.
- **DOC-1:** the README's Content safety section covers SEC-9, the expiry, deletes and backups.
- **TEST-4, TEST-6 and §23:** list the tests and the checklist item of §7.4.

### Upgrade notes

- **Apps without uploads:** nothing to change. Move the pinned copy as SPEC-3 describes.
- **Apps with uploads:**
  - **Image route:** serve uploads from a `GET` route with `auth: 'viewer'` (MEM-5).
  - **Migration:** add the UPL-1 columns (filling `uploader_type`) and the UPL-2 uses, filled from the stored
    content. Set `unused_since` to the migration time for every upload unused then (UPL-8).
  - **Expiry:** add the UPL-3 job. An app that already deletes unused uploads (e.g. after 24 hours, or daily) moves
    to the UPL-3 rule.
  - **Admin:** add the Images tab and its routes (UPL-4). An app with other admin image routes keeps them,
    deprecated, until its next major version (VER-10). Image lists that were plain arrays now paginate (API-8).
  - **Members:** in apps where members upload, add `uploads.membersManage`, the member routes and the **My images**
    page (UPL-5).
  - **SEC-9:** apply the new read and reference rules, and delete any SEC-9 deviation row they make unnecessary.
  - **Docs:** the app's own upgrade notes say that unused uploads are deleted 24 hours after the upgrade (UPL-8).
    Update the README (DOC-1).

## [7.1.0] - 2026-12-03

Two optional additions to member accounts (§9.4) and AGT sign-in (§9.5): **Remember me** and a **link to AGT
IAM** for the AGT password. A minor version (SPEC-4): no rule gets stricter for an app that offers neither, so no
app has to change. Planned in #92.

### Added

- **MEM-11 Remember me** (MAY). An app that offers it follows all of the rule:
  - **Settings:** two dashboard settings, `session.rememberMe` (default `false`) and `session.rememberMeDays`
    (default `30`, 1–90), listed in CFG-5 and CFG-6, and `rememberMe: { enabled, days }` in the public settings
    (CFG-10).
  - **Sign-in:** an optional `rememberMe` on `POST /api/member/login` and `POST /api/member/iam/login`, and a
    **Keep me signed in on this device** checkbox below the local and AGT forms.
  - **Session length:** never shorter than an ordinary session. A local member's remembered session is renewed by
    use and ends `rememberMeDays` after its last use. An AGT member's ends `rememberMeDays` after the sign-in,
    whatever `expiresIn` says, and is never renewed, because only a sign-in refreshes their role, tier and security
    level.
  - **Turning it down:** whenever the effective value changes (dashboard, reset, or `config.yaml` at startup),
    turning it off caps local sessions at `session.ttlHours` and deletes remembered AGT sessions, and lowering the
    days caps every remembered session.
  - **Sign out on all devices** is required wherever Remember me is offered: `POST /api/member/logout` with
    `{ "allDevices": true }`, and an account menu action.
  - **The Admin** MAY sign a member out without deactivating them: `POST /api/admin/members/{id}/logout`,
    **Sign out** in the Members tab.
### Changed

- **IAM-10:** a new **Link to AGT IAM** item (SHOULD). While AGT sign-in is available, the app links to
  `iam.baseUrl`:
  - **Forgot your AGT password? Reset it at AGT IAM** on the sign-in page;
  - **Change your password at AGT IAM** in an AGT member's account menu.

  The address comes from the new `url` in the public settings' `iam` (IAM-1, CFG-10). AGT IAM has no separate reset
  page, so no new setting is needed, and the server makes no new request. IAM-10's Members tab item also lists the
  Admin's **Sign out** (MEM-11).
- **SPEC-4:** states that a MUST inside an optional feature binds only apps that offer it, so adding such a feature
  is minor, as MEM-11 is here.
- **MEM-4:** member sessions may also store `remembered`.
- **MEM-6, MEM-7, MEM-8, IAM-6:** the routes and the account menu name the MEM-11 additions.
- **IAM-7:** a remembered AGT session ends at its MEM-11 expiry, at least `session.rememberMeDays` after the
  sign-in, instead of at `expiresIn`.
- **IAM-8:** the Admin may also sign AGT members out (MEM-11).
- **IAM-12:** the README states that changes in AGT IAM reach a remembered session only at the next sign-in.
- **TEST-3 and §23:** list the MEM-11 tests and checklist item.

### Upgrade notes

Nothing to change: MEM-11's MUSTs bind only apps that offer Remember me (SPEC-4). To offer Remember me, implement MEM-11 completely. To link to AGT IAM, add `iam.url` to the
public settings and the two links (IAM-10).

## [7.0.1] - 2026-12-01

### Added

- App registry (§2.1, NAME-1): `htf-operations-log` (HTF Operations Log, `agtdarkshadow04/agt_htf_operations_log`),
  default port 8083, SQLite.

## [7.0.0] - 2026-12-01

Standardizes two optional features that AGT Knowledge Base and AGT Galactic Trivia ship as deviations: **member
accounts** next to the single Admin (§9.4) and **AGT sign-in** through AGT IAM (§9.5). An app without members needs
no change. Planned in #85.

### Upgrade notes

- **Apps without members:** nothing to change. Move the pinned copy as SPEC-3 describes.
- **Apps with members (§9.4):**
  - **Deviations:** delete the AUTH-1 deviation row.
  - **Routes and tab:** use the MEM-6 and MEM-7 routes and the **Members** tab name. An app with other paths keeps
    them, deprecated, until its next major version (VER-10), e.g. `/api/admin/users` next to
    `/api/admin/members`, and `PUT …/password` next to `POST /api/admin/members/{id}/password`.
  - **Own password:** apps with local members add `POST /api/member/password` if they don't have it.
  - **Member object:** a member in responses has `id` (MEM-6). An app that names it otherwise (e.g. `sub`) adds
    `id` and keeps the old name, deprecated, until its next major version.
  - **Members list:** `GET /api/admin/members` pages with `limit` and `cursor` (API-8), because AGT sign-in creates
    members without the Admin.
  - **Usernames:** refuse new local usernames outside `^[a-z0-9_.-]{3,64}$` (MEM-3). Existing ones keep working.
  - **Security levels:** apps with security levels use the MEM-2 names. The Admin sets local members' levels, and
    a changed level ends the member's other sessions.
- **Apps with AGT sign-in (§9.5):**
  - **Deviations:** delete the Principle 1 and SEC-14 deviation rows.
  - **Public flag:** `GET /api/settings/public` returns `iam: { signIn }` (IAM-1). An app with another name for the
    flag keeps it, deprecated, until its next major version.
  - **Reading IAM's answers:**
    - require `verified` as well as `authenticated`;
    - read `metadata.expiresIn` by its leading number and unit, so `"86400s (24h)"` is 24 hours (IAM-4);
    - refuse a `200` whose `traveller.travellerName` is empty after trimming (`502 iam_bad_gateway`, IAM-4);
    - read only the `error` field of error answers, and never log or return `message` or `travellerFound` (IAM-5);
    - ignore `censusSession` and never store it (IAM-4, IAM-9).
  - **Error mapping (IAM-5):**
    - `400 MISSING_APP_ID` becomes `503 iam_unavailable`;
    - `400 INVALID_IDENTIFIER_FORMAT` becomes `400 validation_failed` with the field code `email_not_allowed`;
    - `NONE` is no longer a refused tier (IAM never sends it).
  - **Role map:** `config.example.yaml` shows a `roleMap` with AGT IAM's tiers (`READ`, `WRITE`, `SUBADMIN1`,
    `SUBADMIN2`, `ADMIN`), not role names (IAM-7).
  - **Sign-in page:** a radio group chooses between a local and an AGT account (IAM-10).
  - **README:** add the IAM-12 section.

### Added

- **Release candidates (SPEC-1, SPEC-2):** the spec MAY tag `vX.Y.Z-rc.N` while a version is unreleased. An app MAY
  pin one only while it builds towards that version.
- **§9.4 Member accounts (MEM-1 to MEM-10):**
  - **Accounts:** optional local and AGT members with app-defined roles checked by `roleAtLeast()`; AGT security
    levels with standard names; local username and password rules.
  - **Sessions:** their own cookie `agt_<app_snake>_member_session` and session table, kept strictly apart from
    the Admin's.
  - **Routes:** the `/api/member/*` routes and the Admin's **Members** tab with `/api/admin/members`. Every change
    that ends access ends sessions.
  - **Backups, OpenAPI and logs:** member sessions are never backed up; the `memberSessionCookie` scheme; audit
    entries with `actor_type: member`.
- **§9.5 AGT sign-in (IAM-1 to IAM-12):**
  - **Configuration:** `iam.enabled` is off by default. `iam.baseUrl`, `iam.appId`, `iam.timeoutSeconds`,
    `iam.defaultRole` and `iam.roleMap` are config-file-only, and `AGT_<APP>_IAM_API_KEY` is in `.env`.
    The Admin's API returns AGT sign-in's status in the admin settings responses, or from `GET /api/admin/iam` where
    those responses can't take a new field (IAM-1).
  - **The IAM contract:** `IamClient` is the one outbound request. The spec records the
    `POST /api/v1/auth/verify` request, which fields of the answer apps read (with sandbox examples), and the
    mapping of every IAM answer to an API-6 error.
  - **The sign-in route:** `POST /api/member/iam/login` calls IAM outside the write lock.
  - **AGT members:** keyed by traveller ID, with the role mapped exactly from the tier at every sign-in. The Admin
    can only activate, deactivate or delete them (`409 managed_by_iam`).
  - **Secrets:** the password, the IAM token and the API key are never stored or logged.
  - **UI, tests and README:** the sign-in page, account menu and Members tab; tests against a fake AGT IAM; the
    README section.
- **Error codes (API-6):** `forbidden`, `iam_disabled`, `app_access_denied`, `managed_by_iam`, `iam_bad_gateway`,
  `iam_unavailable` and `iam_timeout`, and the field code `email_not_allowed`.

### Changed

- **Principles 1 and 2, SEC-14:** the optional AGT sign-in is the one allowed outbound request; apps MAY have
  members.
- **AUTH-1:** apps MAY add members as §9.4 defines them. The Admin never signs in through AGT IAM.
- **Rules extended to members and AGT sign-in:**
  - **Naming and layout:** NAME-2 (member cookie) and REPO-1 (`memberRoutes.ts`, `iam.ts`).
  - **API:** API-1 (member routes) and API-11 (member security values).
  - **Configuration:** CFG-2 (the IAM API key), CFG-5 and CFG-6 (`iam.*`), CFG-10 (`iam.signIn`).
  - **Security:** AUTH-9 (one hook for both), SEC-5 (CSRF on member writes), SEC-7 (member rate limits), SEC-8.
  - **Backups:** BAK-2 and BAK-4 (member sessions).
  - **Logs:** LOG-10, LOG-11 and LOG-23 (member actors).
  - **UI:** UI-7 (account button), UI-8 (Members tab).
  - **Deployment, tests and docs:** DEP-4 (`.env.example`), TEST-4, DOC-1, and the compliance checklist.
- **Header:** the Reference version is AGT Event Calendar 3.1.0 (tag `v3.1.0`), which implements §9.4 and §9.5,
  instead of 3.0.0.
- **Header:** the `Spec version` row says 7.0.0. The `v6.0.3` tag still says 6.0.2, an error fixed on `main` in
  #86.

## [6.0.3] - 2026-11-20

### Added

- App registry (§2.1, NAME-1): `trivia` (AGT Galactic Trivia, `agtdarkshadow04/agt_trivia`), default
  port 8082, SQLite.

## [6.0.2] - 2026-11-19

### Changed

- Header: the Reference version is AGT Event Calendar 3.0.0 (tag `v3.0.0`), the first version that follows 6.0.0,
  instead of the untagged 2.2.0 commit `ba223a7`.

## [6.0.1] - 2026-11-17

### Added

- App registry (§2.1, NAME-1): `knowledge-base` (AGT Knowledge Base, `agtdarkshadow04/agt_knowledge_base`), default
  port 8081, PostgreSQL.

## [6.0.0] - 2026-11-10

The first production-ready version of the specification, and so far the only one. Versions before 6.0.0 were
development releases; apps that follow one should move to 6.0.0 (SPEC-3), using the upgrade notes below.

### Upgrade notes

- **Manifest (BAK-2, BAK-7):** write exactly the listed manifest fields, with `formatVersion` as the integer `1`;
  list every archive entry except `manifest.json`; reject archives with unlisted or missing entries, unsafe paths, or
  a newer `formatVersion` (`422 archive_rejected`). Keep restoring every older `formatVersion`.
- **Restore (BAK-3):** `action=restore` re-runs the whole preview validation on its own upload; remove any preview
  token or cached preview state.
- **Operation lock (BAK-8):** add a lock in every process with the states `idle`, `backup`, `restore`. A second backup or
  restore gets `409 conflict`. Entering a state first drains the writes (backup) or requests and jobs (restore)
  already in progress, for up to 30 s, else `409 conflict` with nothing changed. During a backup, data writes wait up to 30 s, then get `503 maintenance` with
  `Retry-After: 10`. During a restore, every `/api/` route except `GET /api/health` returns `503 maintenance`, health
  returns `{ "status": "maintenance" }`, and background jobs pause. Add `maintenance` to the error codes (API-6) and
  show it in the UI as a notice that retries once (FE-5).
- **Snapshot (BAK-9):** take the database snapshot and copy the uploads inside the `backup` lock, after the drain.
- **Shared lock (BAK-12, DATA-2, #37, #53):** Postgres apps, even with one process, add the control connection, the
  `control.operation` state row, and the two advisory locks: every data write holds the shared write lock (with a
  30 s `lock_timeout`) and checks that the state is `idle` inside it; backup and restore take the operation lock and
  then the write lock exclusively. Add the startup barrier, following the state, pool recreation after a restore,
  aborting at once when the owner's control connection drops, and owner-failure recovery with a `pg_locks` check
  scoped to the current database. Exclude the `control`
  schema from `pg_dump` and from the restore's table of contents. All processes share one data directory. SQLite
  apps run exactly one process. Add the two-process tests (TEST-4).
- **Restore steps (BAK-4, BAK-10, BAK-11):** drain in-flight requests (30 s, else `409 conflict`), close and reopen the
  database or `pg.Pool`, run the post-restore health check, roll back on failure (Postgres: from the pre-restore
  backup), and on a failed rollback stay in maintenance with `<dataDir>/restore-failed.json` and refuse to start while
  that file exists. Sessions are ended only by a successful restore.
- **Password hash check (AUTH-2, BAK-3, #38):** call scrypt only with the fixed options
  `{ N: 2 ** 15, r: 8, p: 1, maxmem: 64 * 1024 * 1024 }`. Before verifying, check the stored hash's format, its
  parameters against the supported profile (`N = 32768, r = 8, p = 1`) and its salt and hash lengths; reject a
  failing hash with `401 invalid_credentials` and a server log `error` without calling scrypt. The restore preview
  rejects a backup whose admin hash fails the check. Add the TEST-4 cases.
- **Setup password and username (AUTH-3, AUTH-5, SRV-8, #45):** at startup, while no admin exists, refuse to start if
  `AGT_<APP>_SETUP_PASSWORD` is longer than 1024 characters. Reject a username that is empty after trimming or longer
  than 64 characters with `400 validation_failed`. Add the TEST-4 cases.
- **Admission (BAK-11, BAK-12, #72, #73, #74):** admit every new request and job through the control connection with a
  fresh read of `control.operation`, not only the first one in a lease; in `restore_failed` admit only the recovery
  session's `GET /api/admin/session` and `POST /api/admin/restore`, checked against the stored hash and expiry. A data
  write that reads `backup` releases its lock and retries for up to 30 seconds instead of failing at once.
- **Rollback list and preview cleanup (BAK-3, BAK-4, BAK-10, #68, #69):** Postgres apps write a rollback list from
  the pre-restore backup's own dump (`pre-restore-backup-<timestamp>.list`, through the allowlist) and roll back with
  it; startup cleanup of the preview database takes the preview lock first and skips when a preview holds it.
- **Restore drain and recovery restore (BAK-8, BAK-11, BAK-12, #66, #67):** Postgres apps add the activity lock:
  each process holds it shared (a lease on the control connection) while it has any `/api/` request or job in
  progress, checks the state inside it, and aborts its requests if the control connection drops; a restore takes it
  exclusively before the write lock. SQLite apps drain a restore with a counter of every request and job. Add the
  `restore_failed` local state and the recovery restore: from `restore_failed`, the recovery session can preview and
  restore without a pre-restore backup or rollback; on failure the app stays in `restore_failed`. Starting an
  operation updates the state conditionally (`WHERE state = 'idle'`) and releases every lock it took on every exit.
- **Data writes by effect (BAK-8, ALT-2, SEC-8, #58):** declare `config: { writesData }` on every route and job and
  route every write to the main database or `uploads/` through `withDataWrite()` (`server/dataWrite.ts`), which
  applies the barrier and makes writing functions throw outside it. Generate the ALTCHA HMAC key (and any other
  `app_secrets`) at startup and after a restore, never in a request. Add the TEST-4 checks.
- **Postgres role, dump scope and preview (DATA-11, BAK-2, BAK-3, BAK-4, BAK-6, DEP-3, DEP-6, TEST-3, #54, #55):**
  - Connect as the non-superuser `agt_<app_snake>` and refuse to start as a superuser. Docker: use the image's
    `postgres` superuser only in `deploy/postgres-init/10-app-role.sh`, keep its password in `.env.db` (read only by
    the `db` service), and create the role, `agt_<app_snake>` and `agt_<app_snake>_preview`. Local: create the role
    with `--no-superuser --no-createdb --no-createrole` and also the preview database. Existing Docker installs move
    their data to a new role by hand (backup, recreate the volume, restore).
  - `pg_dump --schema=public --no-owner --no-privileges` instead of excluding `logs` and `control`.
  - The preview checks the dump's table of contents against the BAK-3 allowlist, restores it into the preview
    database (`database.previewName`), runs the checks there and empties it afterwards. Restore uses the same list.
  - Tests use a database per test server instead of a schema; add the allowlist, preview and superuser tests.
- **Control migrations and startup order (BAK-12, DATA-11, #57):** Postgres apps create the `control` schema with
  numbered `CONTROL_MIGRATIONS` (`server/migrations/control/`, recorded in `control.schema_migrations`) instead of
  `IF NOT EXISTS` statements, and run every startup migration under the migration lock
  `(0, hashtext('agt_<app_snake>_migrations'))` in the BAK-12 order; app migrations wait until no backup or restore
  runs. Refuse to start on a newer control schema.
- **Recovery session and startup (BAK-11, BAK-12, #56):** record the restoring admin's session hash, username and
  expiry when a restore starts (Postgres: in `control.operation`, columns `admin_session_hash`, `admin_username`,
  `admin_session_expires_at`); accept it only until that expiry; clear it on every normal end. Refuse to start while
  the marker file or `restore_failed` is present, including when only one of them is; never clear `restore_failed`
  automatically. Add the README steps to clear both by hand, and the TEST-4 recovery tests.
- **Finishing a restore (BAK-4 step 6, BAK-10, #44):** drop locked settings and clear `sessions` in one transaction
  and roll back if it fails; name set-aside paths `<name>.restore-old-<timestamp>`; a failure deleting them is only a
  warning in the report and the server log, never deleted automatically later; release the lock in a `finally`;
  report success only after the transaction commits. Add the step 6 failure tests (TEST-4) and the Troubleshooting
  entry.
- **Tests and docs:** add the TEST-4 backup format, concurrency and failure tests, and the README Troubleshooting
  entries for "maintenance in progress" and recovering from a failed restore.
- **Error bodies (API-6, #9):** add `code` (and `params` where the table lists them) to every `FieldError`, including
  `notices`, and `params` to the error codes that need values (`rate_limited`, `maintenance`, `file_too_large`,
  `field_too_large`, `defined_in_config`). The shared validators return the same codes. Update the `ErrorBody` and
  `FieldError` schemas. Existing fields keep their meaning, so older clients keep working.
- **AI disclosure (DOC-1, #10):** change the README's disclosure line to exactly
  `> **AI Disclosure:** This software was created using generative AI.` Remove "Its functionality has been verified
  by human review." and any other claim of review or verification.
- **Stack (STACK-1, #12, #39):** move to Node.js 26 (`engines` `{ "node": ">=26.0.0 <27", "npm": ">=11.20.0 <12" }`,
  `node:26-bookworm-slim` in both Dockerfile stages, NodeSource `setup_26.x`, `esbuild --target=node26`), TypeScript `~7.0`, Vite `^8.3` with `@vitejs/plugin-react`
  `^6.3`, and esbuild `^0.28` (Vite 8 needs esbuild 0.27 or newer, and `npm install` fails on the peer
  conflict otherwise). Run `npm run check` afterwards; the reference implementation needed no source changes.
- **Install scripts (STACK-7, #12):** record `allowScripts` in `package.json` (`npm install-scripts approve
  better-sqlite3 esbuild`) so that `npm install-scripts ls` lists nothing.
- **Acceptance tests (§19.1, TEST-2, VER-12, #11, #40):** TEST-6 to TEST-9 are now required. Add the Playwright suite
  (`npm run test:e2e`) and run it in CI after installing Chromium (`npx playwright install --with-deps chromium`, or
  the matching `mcr.microsoft.com/playwright` image), with `workers: 1`, `fullyParallel: false` and first-run setup
  as a setup project; add `playwright.config.ts` and `tests/e2e/`, and ignore `test-results/` and
  `playwright-report/`. Add the proxy `Secure` cookie test to the server tests, and before every release run the manual accessibility checklist, both installation smoke tests and (from the second release on)
  the upgrade and rollback test. Record all results in the release PR; never tag a release with a failing one.
- **Base stylesheet (UI-16, #7):** copy `assets/css/agt-base.css` to `src/agt-base.css` unmodified and make
  `@import './agt-base.css';` the first rule of `src/styles.css`. Then delete from your own CSS everything the base
  file now defines: the `:root` tokens, the three `@font-face` rules, `html`/`body`/`body::before`, selection,
  scrollbars, `:focus-visible`, `.sr-only`, the `.button`, `.field`, `.modal-*`, note and `.admin-notice` rules,
  `.portal-glyphs`/`.portal-code-value` and the reduced-motion override. Keep app-specific variants as modifier classes.
- **Asset licences and credits (UI-15, DOC-1, #41):** ship `public/fonts/NMSFuturaProBook-OFL.txt` and, with the flag
  font, `public/fonts/TwemojiCountryFlags-LICENSE.md`, unmodified and checked against their new SHA-256 rows in
  `assets/README.md`. Add a README **Credits** section after Troubleshooting with each bundled font's name,
  everyone in its credit line, its licence and link, and its source; NMS Glyphs Mono's entry says it is used unmodified
  and non-commercially.
- **Translated errors (I18N-6, #9):** add a translation in every locale for every error code and field code, add
  `src/lib/errors.ts` with `errorText()` and `fieldErrorText()`, and show errors only through them (FE-5). Add the
  TEST-4 translation and error body checks.

### Added

- §12.1 *Archive format*: the full `manifest.json` schema with an example, path rules, and BAK-7 on format versions
  (#5).
- §12.2 *Consistency and concurrency*: BAK-8, the operation lock with draining, `503 maintenance` and `409 conflict`,
  and BAK-9, consistent snapshots (#5, #37).
- BAK-12: the shared operation lock for Postgres apps, so several processes or replicas can share one database and
  data directory (#37). PostgreSQL itself fences the writes: every write holds a shared advisory lock and backup or
  restore takes it exclusively, so a paused or newly started process can never write into a snapshot (#53).
- BAK-10 (rollback) and BAK-11 (failed rollback: maintenance, marker file, refusal to start) (#5).
- API-6: the error body's `params`, and `code` and `params` on every `FieldError`, with a standard table of field
  codes (#9).
- `assets/css/agt-base.css` and UI-16: the normative CSS (tokens, fonts, page background, shared components, focus,
  scrollbars, reduced motion) as a pinned file, extracted from the reference implementation with the 5.2.0 token.
  `scripts/check_spec.py` checks its hash and that its `:root` rule is the UI-1 block (#7).
- STACK-7: apps record an install-script decision for every dependency in `allowScripts`, because npm 11.20 and
  newer skips unapproved install scripts (#12).
- I18N-6: clients translate every error code and field code in all locales; the English `message` is only a fallback
  (#9).
- API-6: `503 maintenance`. TEST-4: backup format, concurrency and failure tests. This also covers #11's test of
  backups under concurrent writes.

### Changed

- BAK-12: every request and job is admitted by a fresh state read (#73); the recovery session's requests are admitted
  in `restore_failed` (#72); a write that sees `backup` waits instead of failing (#74); two wording fixes (#75).
- BAK-10: the Postgres rollback uses a list made from the pre-restore backup's own dump instead of the incoming
  archive's list (#68). BAK-3: startup cleanup of the preview database takes the preview lock (#69).
- BAK-12: a third advisory lock, the activity lock, makes a Postgres restore wait for every request and job in every
  process, not only writes; reads no longer run during a restore (#66). BAK-8, BAK-11: a failed restore has its own
  state, and the recovery session can start a recovery restore from it instead of getting `409` (#67).
- Header and UI-15: the `assets/` links point at this version's tag (`blob/v6.0.0/…`) instead of `main`, so a
  pinned copy links to its own assets; `scripts/check_spec.py` checks that every repository link uses the current
  version's tag. STACK-1: the note on the `engines` upper bound no longer says Node.js 27 is never LTS (#59).
- BAK-8: a data write is defined by what it changes (the main database or uploads), declared per route and job and
  enforced by `withDataWrite()`, instead of by HTTP method; ALT-2: the HMAC key is created at startup (#58).
- BAK-3: a Postgres preview restores the dump into a separate preview database to check it, after an allowlist of
  table-of-contents entries; DATA-11, DEP-3, DEP-6: the app's Postgres role is never a superuser, and Docker keeps
  the bootstrap superuser's password away from the app; BAK-2: dumps contain only the `public` schema (#54, #55).
- BAK-12, DATA-11: the control schema is versioned with its own migrations, and processes starting together set up
  and migrate one at a time under one named migration lock (#57).
- BAK-11: the recovery session is recorded when a restore starts, expires with the original session, and also covers a
  restore whose owner died; a missing marker file no longer clears `restore_failed` at startup (#56).
- AUTH-3: the 1–64 character limit on the trimmed username is a MUST (was SHOULD), matching the request schema.
  AUTH-5 and SRV-8: a setup password longer than the 1024-character request limit stops startup (#45).
- CFG-1: the second source is the process environment, not only `.env`: operator secrets from `.env` plus the
  operational variables in CFG-2 that the Dockerfile, systemd unit, Compose file or tooling set. A clarification; no
  change for apps (#43).
- UI-15: shipping the licence files and crediting the fonts are MUST instead of SHOULD, because the licences require
  them; DOC-1 adds a Credits section; `assets/README.md` lists the licence files with SHA-256, and
  `scripts/check_spec.py` checks them too (#41).
- TEST-6: CI installs the Playwright browser and its system libraries; the suite runs with one worker and a setup
  project for first-run setup; REPO-1 lists `playwright.config.ts` and `tests/e2e/`, and REPO-2 ignores Playwright's
  output directories (#40).
- STACK-1: `engines` pins both release lines with an upper bound, `"node": ">=26.0.0 <27"` and `"npm": ">=11.20.0 <12"`,
  instead of the open-ended `>=26.0.0` (#39).
- AUTH-2: verification accepts only the supported scrypt parameter profile and uses a fixed `maxmem`, instead of
  trusting `N`, `r` and `p` from the stored hash (#38). BAK-3: the preview checks the admin hash.
- BAK-3: `action=restore` re-validates its upload; there is no state between preview and restore (#5).
- BAK-4: restore is an ordered procedure with draining, a database or pool reopen, and a post-restore health check
  (#5). Step 6 is split into commit, clean-up, lock release and response, with defined failure handling, and BAK-10
  also rolls back a failed step 6.1 (#44).
- UI-1, UI-6, UI-9, UI-11, UI-15: the tokens, background and components come from the base stylesheet instead of
  "the reference CSS"; UI-1's block is a reference copy of its `:root` rule (#7).
- STACK-1: Node.js 26 LTS (was 24), TypeScript `~7.0` (was `~5.8`), Vite 8 with `@vitejs/plugin-react` 6 (was Vite 6),
  esbuild `^0.28`. DEP-1, DEP-6 and TEST-1 use Node.js 26 (#12).
- §19.1: TEST-6 to TEST-9 are MUST instead of SHOULD and gate every release; TEST-2: CI also runs `npm run test:e2e`;
  VER-12: the release PR MUST carry the acceptance test results, and a release is never tagged while one fails
  (#11).
- DOC-1: the AI disclosure line no longer claims human review, which the spec never required; it is now
  "This software was created using generative AI." (#10). The spec repository's README says the same of the spec.
- I18N-5, FE-5, FE-6: error text is translated by code, and the shared validators return field codes (#9).
- DATA-2: a SQLite app runs one process; a Postgres app implements BAK-12 and its processes share one data directory
  (#37).
- SRV-11: `GET /api/health` reports `maintenance` during a restore. FE-5: how clients show `503 maintenance`.
- DOC-1: Troubleshooting covers maintenance and failed restores.

## [5.2.0] - 2026-11-10

### Added

- `assets/`: the AGT logo and the fonts apps bundle (NMS Futura, NMS Glyphs Mono and Twemoji Country Flags), with SHA-256, source, copyright and licence for each in `assets/README.md`, and the licence
  texts in `assets/licenses/` (#7). `scripts/check_spec.py` checks the hashes.
- UI-15: apps copy these assets unmodified from the spec repository at their spec tag, SHOULD ship the licence files
  and credit the fonts in their README; the licences' own terms (the logo is all rights reserved, NMS Glyphs Mono is
  non-commercial) apply (#7). The two No Man's Sky fonts are credited to their embedded authors and to Hello
  Games.
- Header rows **Reference version** (AGT Event Calendar 2.2.0, pinned to a commit until it is tagged) and **Assets**
  (#7).
- STACK-5: which versions of Node.js, Vite and other dependencies count as supported, and that apps SHOULD only
  use supported versions within the STACK-1 lines (#12).
- STACK-6: a dependency review (lockfile changes and `npm audit`) in every release PR, and a support review at each
  Node.js LTS change and at least every six months (SHOULD) (#12).
- §19.1 *Acceptance tests*, all SHOULD, run before every release with the results in the release PR (#11):
  - TEST-6: a Playwright browser suite (`npm run test:e2e`) for both entries: setup and sign-in, dialogs and focus,
    accessible names with an automated WCAG 2.2 AA check, no horizontal scroll at each breakpoint and at 300 px,
    and live regions;
  - TEST-7: a manual accessibility checklist (keyboard, screen reader, contrast, zoom and font scale, reduced
    motion, every locale);
  - TEST-8: Docker Compose and local installation smoke tests, and a server test for `Secure` cookies behind a
    proxy;
  - TEST-9: an upgrade from the previous release and a rollback, following the README.
- STACK-1: `@playwright/test` (and optionally `@axe-core/playwright`) as development dependencies; TEST-1: the
  `test:e2e` script, outside `npm run check`.
- UI-3: the community `NMS Alphabet` font is not an AGT asset, because its FontStruct licence prohibits hosting
  it as a web font.

### Changed

- UI-1: `--agt-red-orange` is `#cb4c2b` instead of `#e25530` (#27). White text on it, as UI-9 requires for
  `.button-primary`, was 3.76:1 and failed A11Y-1's 4.5:1; it is now 4.56:1. Apps change the token in their UI-1
  block when they move to this version; nothing else changes.
- A11Y-1: a table of the approved text and background token pairs with their contrast ratios, replacing the claim
  that every token pair passes. `--agt-red` text is not used on `--surface-soft` (4.37:1) (#27).
- §0: "when the spec is silent" refers to the reference implementation at the pinned **Reference version**, not its
  latest commit (#7).
- VER-12: the release PR description SHOULD carry the dependency review (STACK-6) and the acceptance test results
  (TEST-6 to TEST-9).
- UI-5, UI-14: brand assets are copied from the spec repository's `assets/`, not from the reference implementation.

## [5.1.0] - 2026-11-10

### Added

- TEST-4: Postgres apps test that backups contain no `logs` objects and that a restore leaves the log store
  unchanged.
- API-13: the OpenAPI test SHOULD assert each operation's `security` value.
- CFG-2: `AGT_<APP>_TEST_DATABASE_URL`, the test database of Postgres apps (TEST-3).
- API-6: `400 unknown_setting` and `400 invalid_setting` (CFG-8) in the table of standard codes.
- Header rows for the owner, the release date and approval record, and the security contact (#15).
- CFG-6: allowed values of every standard dashboard-editable key (#15).

### Changed

- The PostgreSQL migration rule is now **DATA-11** (#14). It was the second definition of DATA-5, so a citation of
  "DATA-5" did not name one rule. DATA-5 stays the SQLite rule; the content of both rules is unchanged. Apps that
  cite DATA-5 for PostgreSQL migrations (in code comments or the deviations table of `AGENTS.md`) change the
  citation to DATA-11 when they move to this version. `scripts/check_spec.py` no longer exempts DATA-5 from the
  duplicate-ID check.
- Clarifications that keep implementations from diverging (#15):
  - AUTH-3: admin usernames are trimmed, 1–64 characters (SHOULD), and compared exactly; how to compare secrets of
    different lengths in constant time.
  - AUTH-5: length caps on the setup and login fields, and a `bodyLimit` of at most 2 MiB for JSON (SHOULD).
  - API-8: sort order and tie-breakers, cursor encoding, invalid and stale cursors, the default `limit`.
  - API-10: `additionalProperties: false` applies to `params` and `querystring`, and what Fastify's default
    `removeAdditional` does with unknown properties.
  - SEC-7: rate limits are keyed by `request.ip`, which honours `trustProxy`.
  - I18N-1: locale codes are BCP 47 tags; `pt` uses `pt-BR` where the region matters. Codes are never renamed.

### Fixed

- Postgres backups included the log store and a restore overwrote it (#6), contrary to LOG-17: `pg_dump` dumped the
  `logs` schema, and `pg_restore --clean` replaced the audit log and the IP-hash key (`log_meta`) with the backup's
  copies. BAK-2 now dumps with `--exclude-schema=logs`. BAK-4 restores from a filtered table of contents
  (`--use-list`) that leaves out the `logs` schema, so backups made before this fix still restore without
  touching the logs; BAK-3 warns about them. Apps that follow LOG-17 already must make these changes: dump with
  `--exclude-schema=logs` and restore with the filtered list.
- API-11 gave the wrong OpenAPI `security` for first-run setup and login (#8): setup fell under `[]`, hiding the
  CSRF header it needs (SEC-5), and login fell under the admin-write value, claiming a session it cannot need
  (AUTH-9). Both now use `[{ csrfHeader: [] }]`, and API-11 has a table of the four `security` values.
- The lists of environment variables and error codes were incomplete and contradicted themselves (#13). CFG-2 said
  the variables were "limited to this set" but did not list `AGT_<APP>_TEST_DATABASE_URL`, which TEST-3 uses,
  and then allowed other secrets anyway. It now lists that variable and has an explicit rule for app-specific
  secrets (operator-supplied secrets only, listed in `.env.example` and the README). API-6 now says its table is
  the standard set, not an exhaustive list: apps MAY add codes for other situations and SHOULD list every code in
  the `ErrorBody` schema's description.

## [5.0.0] - 2026-11-10

### Upgrade notes

- Pass `maxmem` to every scrypt call (AUTH-2): `64 * 1024 * 1024` when hashing, and at least
  `128 · r · (N + p + 2)` bytes (twice that recommended) computed from the stored hash's parameters when
  verifying. Without it, Node rejects the AUTH-2 parameters and first-run setup and login fail.
- Add a test that hashes and verifies a password with the production options (TEST-4).
- Stop reading `altcha.hmacKey` (ALT-2, CFG-5). Always generate the ALTCHA HMAC key into `app_secrets`. Because
  unknown config keys stop the server (CFG-3), an app that accepted the key MUST NOT reject it straight away:
  keep it in the config schema for one minor release as deprecated (VER-10), ignore its value, and write a
  `warn` server-log entry at startup telling the operator to delete it from `config.yaml`. Remove it from the
  schema in the app's next major release. Ignoring it changes the key, which only invalidates challenges that
  are open at the time of the upgrade.
- Default `server.host` to `127.0.0.1`, read `AGT_<APP>_SERVER_HOST` as the default when `server.host` is not
  set (CFG-2, CFG-5), set `AGT_<APP>_SERVER_HOST=0.0.0.0` in the Dockerfile (DEP-1), and publish the Compose port
  as `"127.0.0.1:<port>:<port>"` (DEP-2). This changes how existing installs behave, so it is a major version of
  the app (VER-3). Its upgrade notes MUST tell operators that the app is now reachable only from its own host and
  how to reach it through a TLS proxy (DEP-10); operators with a proxy on another machine set `server.host` or the
  published address explicitly.
- Optionally (SHOULD), warn in the server log the first time a login or setup request arrives over plain HTTP
  from a non-loopback address (SEC-4).

### Added

- TEST-4: password hashing and verification with the production scrypt options.
- CFG-2: `AGT_<APP>_SERVER_HOST`, the default listen address, set to `0.0.0.0` by the Dockerfile.
- SEC-4: a server-log warning when credentials arrive over plain HTTP from another machine (SHOULD).

### Changed

- CFG-5: `server.host` defaults to `127.0.0.1`; `altcha.hmacKey` is removed.
- ALT-2: the ALTCHA HMAC key is always generated and stored in `app_secrets`.
- SEC-8: table of allowed secret locations (`.env`, `app_secrets`, `log_meta`) and whether each is in backups.
- DEP-1: the Dockerfile sets `AGT_<APP>_SERVER_HOST=0.0.0.0`. DEP-2: Compose publishes `127.0.0.1:<port>:<port>`.
- DEP-10: which `trustProxy` address to use for Docker, and how to expose the app to a proxy on another machine.

### Fixed

- AUTH-2 could not be followed as written: `N = 2^15, r = 8, p = 1` need slightly more than Node's default
  32 MiB `maxmem`, so scrypt threw `ERR_CRYPTO_INVALID_SCRYPT_PARAMS`. AUTH-2 now requires `maxmem` for hashing
  and verification (#2).
- Secret storage rules contradicted each other (#3): SEC-8 allowed secrets only in `.env` and `app_secrets`, but
  CFG-5 and ALT-2 allowed the ALTCHA HMAC key in `config.yaml` (and so in every backup, BAK-2), and LOG-12 keeps
  the IP-hash key in `log_meta`. SEC-8 now lists every allowed location and whether it is in backups, and the
  key can no longer be configured.
- A default install exposed plaintext admin login on every interface (#4): `server.host` defaulted to `0.0.0.0`
  and Compose published the port on all interfaces, contradicting principle 3 (*Secure by default*). The app is
  now reachable only from its own host until the operator puts a TLS proxy in front (SEC-4, DEP-10).

## [4.0.0] - 2026-11-10

### Upgrade notes

- Copy `agt-webapp-spec.md` from the `v4.0.0` tag to `docs/agt-webapp-spec.md` in your app, unmodified, and name
  the version and tag in `AGENTS.md` (SPEC-2, DOC-2).
- Move any deviations your app listed in the spec itself into the deviations table of its `AGENTS.md`. The spec
  no longer has an Appendix A.

### Added

- §0.1 *Where the spec lives*: this repository is the source of truth, and spec releases are `vX.Y.Z` tags
  (SPEC-1). Apps keep a pinned, unmodified copy (SPEC-2) and move to a new spec version in a PR of their own
  (SPEC-3). Changes to the spec go to this repository with a version bump and a CHANGELOG entry, keeping
  requirement IDs stable (SPEC-4).
- `docs/agt-webapp-spec.md` in the repository layout (REPO-1), and a checklist item for the pinned copy.
- A **Source** row in the header.

### Changed

- DOC-2: `AGENTS.md` links to the pinned copy and names its version and source tag.
- WF-4: proposed spec changes are PRs to this repository.
- The reference implementation and the app registry now point to `agtdarkshadow04/agt_event_calendar`.

### Removed

- Appendix A (the reference implementation's deviations). They are listed in the calendar's `AGENTS.md`. The
  note that the calendar's app-specific features are examples, not templates, moved to §0.

## [3.0.0] - 2026-11-09

### Added

- §21 *Versioning and releases* (VER-1..13): Semantic Versioning for apps, what counts as major, minor and patch,
  a bump in each PR, `CHANGELOG.md` with upgrade notes, deprecation before removal, `vX.Y.Z` tags with GitHub
  Releases, and installations that check out release tags (calendar PR #53).

### Changed

- API-12, DEP-5, DEP-6, DEP-9, DOC-1, TEST-4, WF-5 and the checklist refer to §21. Agent workflow and the
  checklist became §22 and §23.

## [2.0.0] - 2026-11-09

### Added

- §13 *Logging* (LOG-1..23): a server log and an audit log in a separate log store, shown in the admin dashboard,
  with an audit hook, IP pseudonymization, retention settings and exports, and kept out of backups (calendar
  PR #50).

### Changed

- Sections 13–21 became 14–22. STACK-1, REPO-1, SRV-6, DATA-10, CFG-5, BAK-2, BAK-4, FE-2, UI-8, TEST-4 and DOC-1
  were updated for logging.

## [1.0.1] - 2026-11-09

### Changed

- Appendix A lists only the reference implementation's remaining deviations, after the calendar was brought into
  compliance (calendar PR #49).

## [1.0.0] - 2026-11-09

### Added

- First release: stack, layout, REST API and OpenAPI, data storage, configuration, single-admin first run,
  security, ALTCHA, backups, frontend, visual design system (including UI-14 portal glyphs), accessibility,
  internationalization, Docker Compose and systemd deployment, testing, documentation and agent workflow
  (calendar PR #48).
