#!/usr/bin/env python3
"""Checks the two spec documents, agt-webapp-spec.md (the app spec) and agt-webapp-core-spec.md (the core spec),
as one set of rules:

- internal links resolve in their own document, and every section number is in exactly one document and every `§N`
  that is named exists in one of them;
- requirement IDs are unique across both, every ID cited in them, CHANGELOG.md and README.md is defined, and no ID of
  the previous release tag has gone (a removed rule keeps its ID, marked *Removed*; an ID may move between documents);
- every rule states its strength with MUST, SHOULD or MAY and has no lowercase "must" or "should" outside code and
  quotes, and every APP rule names in its label the core rules whose app half it is (SPEC-10);
- every error code named with its status (`409 conflict`) is in the API-6 status table, and every config.yaml key of a
  known group (`session.ttlHours`) is in CFG-5 or CFG-6;
- both headers give the version of the newest CHANGELOG.md entry, and links into this repository use its tag;
- rules.json is what the documents generate (SPEC-5);
- every file in assets/ matches the SHA-256 in assets/README.md (and every listed file exists);
- every major version's upgrade notes from 9.0.0 on have the SPEC-8 checklist shape.

Exits 1 on any problem.

Usage: python3 scripts/check_spec.py          check
       python3 scripts/check_spec.py --write  regenerate rules.json first
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCUMENTS = {'app': 'agt-webapp-spec.md', 'core': 'agt-webapp-core-spec.md'}
docs = {name: (ROOT / file).read_text(encoding='utf-8') for name, file in DOCUMENTS.items()}
app_spec, core_spec = docs['app'], docs['core']
both = '\n'.join(docs.values())
changelog = (ROOT / 'CHANGELOG.md').read_text(encoding='utf-8')
problems: list[str] = []


def slug(heading: str) -> str:
    """GitHub's heading anchor."""
    text = re.sub(r'[^\w\- ]', '', heading.strip().lower())
    return text.replace(' ', '-')


headings = 0
for name, text in docs.items():
    anchors = {slug(m.group(1)) for m in re.finditer(r'^#{1,6} (.+)$', text, re.M)}
    headings += len(anchors)
    for link in sorted(set(re.findall(r'\]\(#([^)]+)\)', text))):
        if link not in anchors:
            problems.append(f'{DOCUMENTS[name]}: broken internal link: #{link}')

# One numbering covers both documents, so `§N` alone says which section is meant.
SECTION = re.compile(r'^#{2,3} (\d+(?:\.\d+)?)\.? (.+)$', re.M)
numbers = [m.group(1) for text in docs.values() for m in SECTION.finditer(text)]
for number in sorted({n for n in numbers if numbers.count(n) > 1}):
    problems.append(f'section number used more than once: {number}')
for name, text in docs.items():
    for number in sorted(set(re.findall(r'§(\d+(?:\.\d+)?)', text)) - set(numbers)):
        problems.append(f'{DOCUMENTS[name]}: names a section that does not exist: §{number}')

# Requirement IDs are defined as **PREFIX-N**, optionally with a label: **DATA-5 (SQLite)**.
# Every ID is defined exactly once (SPEC-4).
DEFINITION = r'^- \*\*([A-Z0-9]+-\d+)(?: \([^)*]*\))?\*\*'
defined_in = {name: re.findall(DEFINITION, text, re.M) for name, text in docs.items()}
defined = [rule_id for ids in defined_in.values() for rule_id in ids]
for rule_id in sorted(set(defined)):
    if defined.count(rule_id) > 1:
        problems.append(f'requirement ID defined more than once: {rule_id}')
prefixes = {rule_id.split('-')[0] for rule_id in defined}
cited = set(re.findall(r'\b(' + '|'.join(sorted(prefixes)) + r')-(\d+)\b', both))
for prefix, number in sorted(cited):
    if f'{prefix}-{number}' not in defined:
        problems.append(f'cited but never defined: {prefix}-{number}')

for name, text in (('CHANGELOG.md', changelog), ('README.md', (ROOT / 'README.md').read_text(encoding='utf-8'))):
    for rule_id in sorted(set(re.findall(r'\b((?:' + '|'.join(sorted(prefixes)) + r')-\d+)\b', text))):
        if rule_id not in defined:
            problems.append(f'{name} cites a requirement ID the spec does not define: {rule_id}')

# Each rule's text runs from its **ID** to the next rule or heading. A removed rule keeps its ID with the text
# *Removed …* and is exempt from the wording checks.
# Rules checked to need only their one SHOULD or MAY.
ONLY_ONE_KEYWORD = {'STACK-5', 'STACK-6'}
levels: dict[str, str | None] = {}
removed: set[str] = set()
app_half: dict[str, list[str]] = {}  # an APP rule -> the core rules its label names (SPEC-10)
starts = {name: list(re.finditer(DEFINITION, text, re.M)) for name, text in docs.items()}
for name, spec in docs.items():
    for index, start in enumerate(starts[name]):
        rule_id = start.group(1)
        end = starts[name][index + 1].start() if index + 1 < len(starts[name]) else len(spec)
        heading = re.search(r'^#{1,6} ', spec[start.end():end], re.M)
        text = spec[start.end():start.end() + heading.start()] if heading else spec[start.end():end]
        levels[rule_id] = None
        if text.lstrip().startswith('*Removed'):
            removed.add(rule_id)
            continue
        if rule_id.startswith('APP-'):
            label = re.match(r'\s*\*\*([^*]+)\*\*', text)
            app_half[rule_id] = re.findall(r'\b[A-Z0-9]+-\d+\b', label.group(1)) if label else []
            for core_id in app_half[rule_id]:
                if core_id not in defined_in['core']:
                    problems.append(f'{rule_id} names {core_id}, which is not a rule of the core spec (SPEC-10)')
            if name != 'app' or not app_half[rule_id]:
                problems.append(f'{rule_id} must be in the app spec and name its core rules in its label (SPEC-10)')
        text = re.sub(r'```.*?```', '', text, flags=re.S)
        # Code spans and quotes may wrap onto the next line, but never across a blank line.
        text = re.sub(r'`(?:[^`\n]|\n(?!\s*\n))*`', '', text)
        text = re.sub(r'"(?:[^"\n]|\n(?!\s*\n))*"', '', text)
        # A keyword used as a noun ("a new or stricter MUST", "its MUSTs", "a new SHOULD/MAY") binds nothing.
        binding = re.sub(r'\b(?:a|new|stricter)( or stricter)? (?:MUST|SHOULD|MAY)\b|\b(?:MUST|SHOULD|MAY)s\b'
                         r'|SHOULD/MAY', '', text)
        keywords = re.findall(r'\b(MUST|SHOULD|MAY)\b', binding)
        levels[rule_id] = next((k for k in ('MUST', 'SHOULD', 'MAY') if k in keywords), None)
        if not keywords:
            problems.append(f'{rule_id} has no MUST, SHOULD or MAY')
        elif 'MUST' not in keywords and len(keywords) == 1 and rule_id not in ONLY_ONE_KEYWORD:
            problems.append(f'{rule_id} has one {keywords[0]} and no MUST: give every binding sentence a keyword, '
                            f'or add the rule to ONLY_ONE_KEYWORD')
        for word in sorted(set(re.findall(r'\b(must|should)\b', text))):
            problems.append(f'{rule_id} has a lowercase "{word}": use the keyword, or other words')

VERSION = r'\| \*\*Spec version\*\* \| (\d+\.\d+\.\d+) \|'
version = re.search(VERSION, app_spec)
core_version = re.search(VERSION, core_spec)
if (version and version.group(1)) != (core_version and core_version.group(1)):
    problems.append('the two documents do not have the same "Spec version"')

# The rule index (SPEC-5): rules.json, built from the rules and the tag table of §0.2. `--write` rewrites it; without
# it, a rules.json that differs from what this file builds is a problem.
def plain(markdown: str) -> str:
    """Markdown to one line of text: links to their text, no emphasis or code marks."""
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', markdown)
    return ' '.join(text.replace('**', '').replace('`', '').split())


tag_rules: dict[str, tuple[set[str], set[str]]] = {}
tag_table = re.search(r'^\| Tag \|.*?\n((?:\|.*\n)+)', app_spec, re.M)
for row in re.findall(r'^\| `([a-z-]+)` \| [^|]+ \| ([^|]+) \|$', tag_table.group(1) if tag_table else '', re.M):
    tag_rules[row[0]] = (set(re.findall(r'§(\d+(?:\.\d+)?)', row[1])),
                         set(re.findall(r'\b[A-Z0-9]+-\d+\b', row[1])))
    for rule_id in tag_rules[row[0]][1] - set(defined):
        problems.append(f'the tag table of §0.2 names an undefined rule: {rule_id}')
if not tag_rules:
    problems.append('no tag table in §0.2')
# The example app profile of SPEC-6 must be one an app could keep.
profile = re.search(r'^- \*\*SPEC-6\*\*.*?```json\n(.*?)```', app_spec, re.M | re.S)
try:
    example = json.loads(profile.group(1)) if profile else None
except ValueError:
    example = None
if not isinstance(example, dict) or set(example) != {'app', 'specVersion', 'features'}:
    problems.append('SPEC-6 has no example profile with exactly app, specVersion and features')
else:
    features = example['features']
    if features != sorted(features) or set(features) - set(tag_rules):
        problems.append(f'the SPEC-6 example lists unknown or unsorted features: {features}')
    if len({'sqlite', 'postgres'} & set(features)) != 1:
        problems.append('the SPEC-6 example must list exactly one of sqlite and postgres')
    if version and example['specVersion'] != version.group(1):
        problems.append(f'the SPEC-6 example names spec {example["specVersion"]}, not {version.group(1)}')
index_rules = []
index_sections = []
split_into = {core_id: [app_id for app_id, ids in app_half.items() if core_id in ids]
              for core_id in {c for ids in app_half.values() for c in ids}}
for document, spec in docs.items():
    section_of = [(m.start(), m.group(1), m.group(2)) for m in SECTION.finditer(spec)]
    for start in starts[document]:
        line = spec.count('\n', 0, start.start()) + 1
        # A rule runs to the next rule or heading (its tables and closing paragraphs included), less blanks.
        following = [m.start() for m in re.finditer(r'^(?:- \*\*[A-Z0-9]+-\d+|#{1,6} )', spec[start.end():], re.M)]
        lines = spec[start.start():start.end() + following[0] if following else len(spec)].rstrip().split('\n')
        last = len(lines) - 1
        number, title = next((n, t) for pos, n, t in reversed(section_of) if pos < start.start())
        tags = sorted(tag for tag, (sections, ids) in tag_rules.items()
                      if start.group(1) in ids or any(number == s or number.startswith(s + '.') for s in sections))
        body = plain('\n'.join(lines[:last + 1])[start.end() - start.start():])
        label = re.match(r'\*\*([^*]+)\*\*', spec[start.end():].lstrip())
        rest = re.sub(r'^\s*\([^)]*\)[.:]?', '', body[len(plain(label.group(1))):]) if label else body
        # The first sentence, joined with the next part when it is only a label ("Errors:", "Server:").
        pieces = re.split(r'(?<!e\.g)(?<!i\.e)(?<!etc)([.;]|:(?= -|\s*$| [A-Z]))(?:\s+|$)', rest.strip())
        sentence = re.sub(r'^-\s+', '', pieces[0].strip())
        while len(pieces) > 2 and (len(sentence.split()) < 4 or sentence.count('(') > sentence.count(')')):
            sentence += pieces[1] + ' ' + re.sub(r'^-\s+', '', pieces[2].strip())
            pieces = pieces[2:]
        summary = (plain(label.group(1)).rstrip('.') + ': ' if label else '') + sentence
        rule_id = start.group(1)
        split = {'appRules': split_into[rule_id]} if rule_id in split_into else (
            {'coreRules': app_half[rule_id]} if rule_id in app_half else {})
        index_rules.append({'id': rule_id, 'document': document, 'section': number, 'sectionTitle': title,
                            'binds': 'removed' if rule_id in removed else 'both' if rule_id in split_into else document,
                            **split, 'level': levels[rule_id], 'appliesTo': tags or ['all'],
                            'lines': [line, line + last],
                            'summary': summary if len(summary) <= 160 else summary[:159].rstrip() + '…'})
    # Each section's introduction: the text between its heading and its first rule or subheading, which can bind too.
    for pos, number, title in section_of:
        heading_line = spec.count('\n', 0, pos) + 1
        body_start = spec.index('\n', pos) + 1
        following = re.search(r'^(?:- \*\*[A-Z0-9]+-\d+|#{1,6} )', spec[body_start:], re.M)
        intro = spec[body_start:body_start + following.start() if following else len(spec)]
        first = heading_line + 1 + len(intro) - len(intro.lstrip('\n'))  # skip the blank lines after the heading
        tags = sorted(tag for tag, (sections, _) in tag_rules.items()
                      if any(number == s or number.startswith(s + '.') for s in sections))
        index_sections.append({'section': number, 'document': document, 'title': title, 'appliesTo': tags or ['all'],
                               'heading': heading_line,
                               'intro': [first, first + intro.strip('\n').count('\n')] if intro.strip() else None})
# One rule per line, so a change to a rule is a one-line diff.
rules_json = ('{\n  "specVersion": ' + json.dumps(version.group(1) if version else None) + ',\n  "sections": [\n'
              + ',\n'.join('    ' + json.dumps(section, ensure_ascii=False) for section in index_sections)
              + '\n  ],\n  "rules": [\n'
              + ',\n'.join('    ' + json.dumps(rule, ensure_ascii=False) for rule in index_rules) + '\n  ]\n}\n')
rules_file = ROOT / 'rules.json'
if '--write' in sys.argv[1:]:
    rules_file.write_text(rules_json, encoding='utf-8')
elif not rules_file.is_file() or rules_file.read_text(encoding='utf-8') != rules_json:
    problems.append('rules.json is out of date: run python3 scripts/check_spec.py --write')

# Every `NNN code` the spec names is a row of the API-6 status table, with that status.
api6 = re.search(r'^- \*\*API-6\*\*.*?(?=^- \*\*API-7\*\*)', core_spec, re.S | re.M)
status_codes = set()
for status, cell in re.findall(r'^\s*\| (\d{3}) \| ([^|]+) \|', api6.group(0) if api6 else '', re.M):
    status_codes |= {(status, code) for code in re.findall(r'`([a-z_<>]+)`', cell)}
for status, code in sorted(set(re.findall(r'`(\d{3}) ([a-z_<>]+)`', both))):
    if (status, code) not in status_codes:
        problems.append(f'`{status} {code}` is not in the API-6 status table')

# Every config.yaml key named in backticks (`group.key`, optionally `group.key: value`) whose group is a CFG-5 group
# is a key of the CFG-5 block or the CFG-6 table. <list> and <webhook> match any name.
cfg5 = re.search(r'\*\*CFG-5\*\*.*?```yaml\n(.*?)```', core_spec, re.S)
config_keys: set[str] = set()
path: list[str] = []
for line in (cfg5.group(1) if cfg5 else '').splitlines():
    key = re.match(r'\s*#( +)([A-Za-z<>][\w<>*]*):', line)
    if key:
        path = path[:(len(key.group(1)) - 1) // 2] + [key.group(2)]
        config_keys.add('.'.join(path))
cfg6 = re.search(r'^- \*\*CFG-6\*\*.*?(?=^- \*\*CFG-7\*\*)', core_spec, re.S | re.M)
config_keys |= set(re.findall(r'^\s*\| `([a-z][\w.]*)`', cfg6.group(0) if cfg6 else '', re.M))
groups = {key.split('.')[0] for key in config_keys}
NOT_CONFIG_KEYS = {'iam.url'}  # a field of GET /api/settings/public (IAM-1)


def is_config_key(name: str) -> bool:
    parts = name.split('.')
    return any(len(c) == len(parts) and all(a == b or a.startswith('<') for a, b in zip(c, parts))
               for c in (key.split('.') for key in config_keys))


for name in sorted(set(re.findall(r'`([a-z][A-Za-z]*(?:\.[a-zA-Z][A-Za-z0-9]*)+)(?::[^`]*)?`', both))):
    if (name.split('.')[0] in groups and name not in NOT_CONFIG_KEYS
            and not re.search(r'\.(html|sqlite|yaml|json|md|ts|tsx|css|mjs)$', name) and not is_config_key(name)):
        problems.append(f'`{name}` is not a config.yaml key of CFG-5 or CFG-6')

newest = re.search(r'^## \[(\d+\.\d+\.\d+)\]', changelog, re.M)
if not version:
    problems.append('no "Spec version" row in the header')
elif not newest or newest.group(1) != version.group(1):
    problems.append(f'spec version {version.group(1)} is not the newest CHANGELOG.md heading')
else:
    # Links into this repository must point at this version's tag, so a pinned copy never follows main.
    for ref in sorted(set(re.findall(r'agt_webapp_specification/(?:blob|tree)/([^/)\s]+)/', both))):
        if ref != f'v{version.group(1)}':
            problems.append(f'repository link uses {ref!r} instead of the tag v{version.group(1)}')

# No requirement ID defined at the newest release tag before this version has gone: a removed rule keeps its ID.
if version:
    try:
        tags = subprocess.run(['git', '-C', str(ROOT), 'tag', '--list', 'v*'], capture_output=True, text=True,
                              check=True).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        tags = None
    if tags is None:
        print('not a git checkout: skipped the comparison with the previous release tag')
    else:
        def key(tag: str) -> tuple[int, ...]:
            return tuple(int(part) for part in tag[1:].split('.'))
        current = key(f'v{version.group(1)}')
        older = sorted((t for t in tags if re.fullmatch(r'v\d+\.\d+\.\d+', t) and key(t) < current), key=key)
        if not older:
            problems.append('no earlier release tag v*: fetch the tags (git fetch --tags)')
        else:
            # An older tag may have one document only. An ID that moved to the other document is not gone.
            previous = ''.join(subprocess.run(['git', '-C', str(ROOT), 'show', f'{older[-1]}:{file}'],
                                              capture_output=True, text=True).stdout for file in DOCUMENTS.values())
            if not previous:
                problems.append(f'could not read the spec at {older[-1]}')
            gone = set(re.findall(r'\*\*([A-Z0-9]+-\d+)(?: \([^)*]*\))?\*\*', previous)) - set(defined)
            for rule_id in sorted(gone):
                problems.append(f'{rule_id}, defined at {older[-1]}, is gone: keep the ID and mark it *Removed*')

# assets/README.md lists each asset as | `path` | purpose | `sha256` |, paths relative to assets/.
assets_dir = ROOT / 'assets'
listed = dict(re.findall(r'^\| `([^`]+)` \| [^|]+ \| `([0-9a-f]{64})` \|$',
                         (assets_dir / 'README.md').read_text(encoding='utf-8'), re.M))
for path, digest in sorted(listed.items()):
    file = assets_dir / path
    if not file.is_file():
        problems.append(f'assets/README.md lists a missing file: assets/{path}')
    elif hashlib.sha256(file.read_bytes()).hexdigest() != digest:
        problems.append(f'SHA-256 of assets/{path} does not match assets/README.md')
for file in sorted(assets_dir.rglob('*')):
    rel = file.relative_to(assets_dir).as_posix()
    if file.is_file() and rel != 'README.md' and rel not in listed:
        problems.append(f'assets/{rel} is not listed in assets/README.md')

# The base stylesheet's :root rule must be the UI-1 token block, byte for byte (after removing the indent).
ui1 = re.search(r'\*\*UI-1\*\*.*?```css\n(.*?)```', core_spec, re.S)
base_css = assets_dir / 'css' / 'agt-base.css'
if ui1 and base_css.is_file():
    block = '\n'.join(line[2:] if line.startswith('  ') else line for line in ui1.group(1).splitlines())
    if block.strip() not in base_css.read_text(encoding='utf-8'):
        problems.append('assets/css/agt-base.css does not contain the UI-1 :root block verbatim')

# SPEC-8: from 9.0.0 on, a major version's upgrade notes are #### groups, each a `- [ ]` checklist, then optionally
# `Per app:` and `- **App:**` bullets that each hold a `  - [ ]` checklist; no numbered lists, no steps elsewhere.
LIST_ITEM = re.compile(r'^(\s*)([-*+]|\d+[.)])\s')
for m in re.finditer(r'^## \[(\d+)\.0\.0\][^\n]*\n(.*?)(?=^## \[|\Z)', changelog, re.M | re.S):
    if int(m.group(1)) < 9:
        continue
    notes = re.search(r'^### Upgrade notes\n(.*?)(?=^### |\Z)', m.group(2), re.M | re.S)
    where = f'CHANGELOG.md {m.group(1)}.0.0 upgrade notes'
    if not notes:
        problems.append(f'{where}: missing (SPEC-8)')
        continue
    groups = re.split(r'^#### ', notes.group(1), flags=re.M)
    if len(groups) < 2:
        problems.append(f'{where}: no #### groups (SPEC-8)')
    if any(LIST_ITEM.match(line) for line in groups[0].splitlines()):
        problems.append(f'{where}: a list before the first #### group (SPEC-8)')
    for group in groups[1:]:
        title, *lines = group.splitlines()
        def bad(what, line='', title=title):
            found = f': {line.strip()[:60]}' if line else ''
            problems.append(f'{where}: {what} in "{title}"{found} (SPEC-8)')
        if not re.search(r'\([^)]*\b[A-Z][A-Z0-9]*-\d+\b[^)]*\): \S', title):
            bad('a title without rule IDs and apps')
        per_app = False   # after the `Per app:` line
        app = None        # the per-app bullet being read, and whether it has a checkbox
        for line in lines:
            item = LIST_ITEM.match(line)
            if line == 'Per app:':
                per_app = True
                continue
            if not item:
                continue
            indent, marker = len(item.group(1)), item.group(2)
            if marker not in ('-',):
                bad('a list item that is not `- `', line)
            elif indent == 0 and line.startswith('- **'):
                if not per_app:
                    bad('a per-app bullet before `Per app:`', line)
                if app and not app[1]:
                    bad('a per-app bullet without a checklist', app[0])
                app = [line, False]
            elif indent == 0:
                if not line.startswith('- [ ] '):
                    bad('a step without a checkbox', line)
                elif per_app:
                    bad('a general step after `Per app:`', line)
                app = None
            elif indent == 2 and app:
                if line.startswith('  - [ ] '):
                    app[1] = True
                else:
                    bad('a per-app step without a checkbox', line)
        if app and not app[1]:
            bad('a per-app bullet without a checklist', app[0])
        if not any(line.startswith('- [ ] ') for line in lines):
            bad('no checklist')

for problem in problems:
    print(problem)
print(f'{len(defined)} requirement IDs, {headings} headings, {len(listed)} assets: ' + ('FAILED' if problems else 'OK'))
sys.exit(1 if problems else 0)
