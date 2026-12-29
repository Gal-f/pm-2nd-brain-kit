#!/usr/bin/env python3
"""Regenerate INDEX.md — the token-efficient map of the knowledge base.

Scans knowledge .md files, reads their YAML frontmatter, and writes INDEX.md
grouped by folder, one line per file. Appends a Lint section flagging:
missing frontmatter, missing summary, tags in neither the taxonomy nor
people.md (reported per-vocabulary), ambiguous person tags (first name shared
by several people.md entries), partial/malformed dates, filenames violating
the YYMMDD-slug convention, and unresolved [?] markers left in summaries for
the owner to complete (aged against the 2-week SLA). Projects-layer lint: dangling
Canonical connective-index links, invalid project scope/status values, and
drafts missing status: draft. Open threads in reference/open-threads.md that
carry a `- **Project:** <slug>` line (comma-separated for several projects) are
listed under their project; a tag naming a non-existent project is linted.

Stdlib only. Idempotent. Safe to run on every file save (wired to a
PostToolUse hook in .claude/settings.json).
"""
import argparse
import re
import sys
from datetime import date as _date
from pathlib import Path

# Defaults index the folder this script lives in; --root lets the same script
# index another brain folder.
ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "INDEX.md"
TAXONOMY = ROOT / "procedures" / "meeting-tags-taxonomy.md"
PEOPLE = ROOT / "reference" / "people.md"

# Folders scanned, in display order. Subfolders are grouped separately.
SECTIONS = [
    "inbox",
    "meeting-summaries",
    "knowledge",
    "reference",
    "procedures",
    "members",
]
EXCLUDE_DIRS = {"archive", "node_modules", ".remember", ".claude", ".git"}
EXCLUDE_FILES = {"README.md", "CLAUDE.md", "INDEX.md"}

FM_KEYS = ("title", "type", "date", "updated", "summary", "status", "variant")

# people.md sections whose "- **Name**" bullets are NOT people. "Teams & org
# units" lists org units named after their lead ("- **Priya's group**"), and
# "Companies quick reference" lists groupings ("- **Competitors:**"). Counting
# those as people made a lead's first name look like it belonged to two
# entries, so a note tagged with that name drew a spurious "ambiguous person
# tag" warning. Matched case-insensitively as a substring of the `## ` heading.
NON_PEOPLE_SECTIONS = ("teams & org units", "companies quick reference",
                       "archetype")

# Projects layer (optional, not used by the starter kit; dormant until a
# projects/ folder exists): project READMEs live at projects/<slug>/README.md or members/<m>/projects/<slug>/,
# are rendered in a dedicated "## Projects" section (drafts nested under
# their project), and their "### Canonical / owned" zone is the single
# source of membership — reverse membership is computed here, never
# hand-maintained in content files.
PROJECT_SCOPES = {"personal", "team"}
PROJECT_STATUSES = {"active", "completed", "abandoned"}
_STATUS_RANK = {"active": 0, "completed": 1, "abandoned": 2}


def parse_frontmatter(text):
    """Minimal YAML frontmatter reader: scalars, inline [a, b] and block lists."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    fm = {}
    current_list = None
    for line in text[4:end].splitlines():
        item = re.match(r"^\s+-\s+(.*)$", line)
        if item and current_list is not None:
            fm[current_list].append(item.group(1).strip().strip('"\''))
            continue
        m = re.match(r"^(\w+):\s*(.*)$", line)
        if not m:
            continue
        key, val = m.group(1), m.group(2).strip()
        if val.startswith("[") and val.endswith("]"):
            fm[key] = [t.strip().strip('"\'') for t in val[1:-1].split(",") if t.strip()]
            current_list = None
        elif val == "":
            fm[key] = []
            current_list = key
        else:
            fm[key] = val.strip('"\'')
            current_list = None
    return fm


def in_project_dir(rel_parts):
    """True for files inside a project folder (top-level projects/ or
    members/<m>/projects/) — rendered in the Projects section, not the
    regular folder walk."""
    if rel_parts and rel_parts[0] == "projects":
        return True
    return len(rel_parts) > 3 and rel_parts[0] == "members" and rel_parts[2] == "projects"


def parse_canonical_links(readme_text):
    """Repo-root-relative link targets in the README's 'Canonical / owned'
    zone (until the next heading). External http(s) links are ignored."""
    m = re.search(r"^###\s+Canonical.*?$(.*?)(?=^#{1,3}\s|\Z)",
                  readme_text, re.M | re.S)
    if not m:
        return []
    targets = []
    for t in re.findall(r"\]\(([^)\s]+)\)", m.group(1)):
        if t.startswith(("http://", "https://")):
            continue
        path = t.split("#", 1)[0]
        if path:
            targets.append(path)
    return targets


def collect_projects():
    """Project folders from both roots, each with README frontmatter, nested
    drafts, other stray .md files, and Canonical link targets. EVERY .md in a
    project folder is collected (those under drafts/ vs everything else) so no
    file inside a project is invisible to the index."""
    projects = []
    for pattern in ("projects/*/README.md", "members/*/projects/*/README.md"):
        for readme in sorted(ROOT.glob(pattern)):
            folder = readme.parent
            text = readme.read_text(encoding="utf-8-sig", errors="replace")
            drafts, others = [], []
            for md in sorted(folder.rglob("*.md")):
                if md.parent == folder and md.name == "README.md":
                    continue  # the project README itself, rendered separately
                entry = {"path": md.relative_to(ROOT).as_posix(), "name": md.name,
                         "fm": parse_frontmatter(md.read_text(encoding="utf-8-sig", errors="replace"))}
                if md.relative_to(folder).parts[0] == "drafts":
                    drafts.append(entry)
                else:
                    others.append(entry)
            projects.append({"slug": folder.name,
                             "rel": readme.relative_to(ROOT).as_posix(),
                             "fm": parse_frontmatter(text),
                             "drafts": drafts,
                             "others": others,
                             "canonical": parse_canonical_links(text)})
    return projects


OPEN_THREADS_REL = "reference/open-threads.md"
_THREAD_TAG = re.compile(r"^-\s+\*\*Project:\*\*\s*(.+?)\s*$")


def github_anchor(heading, seen):
    """GitHub-style heading anchor: strip link/markup, lowercase, drop
    punctuation, spaces to hyphens; repeated headings get -1, -2, ... in
    document order (`seen` carries the counts across one file)."""
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading).lower()
    slug = re.sub(r"[^\w\- ]", "", t).replace(" ", "-")
    n = seen.get(slug, 0)
    seen[slug] = n + 1
    return slug if n == 0 else f"{slug}-{n}"


def parse_open_thread_tags(text):
    """Threads tagged for a project in reference/open-threads.md: a `### `
    thread whose body has a `- **Project:** <slug>[, <slug>...]` line.
    Returns [{title, anchor, projects, resolved}] in document order; `resolved`
    is true under a `## Resolved` section. Generic: any slug, any project."""
    threads, seen = [], {}
    section, current, in_fence = "", None, False
    for line in text.splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        h = re.match(r"^(#{1,6})\s+(.*?)\s*$", line)
        if h:
            anchor = github_anchor(h.group(2), seen)
            if len(h.group(1)) <= 2:
                section, current = h.group(2), None
            elif len(h.group(1)) == 3:
                current = {"title": h.group(2), "anchor": anchor, "projects": [],
                           "resolved": section.lower().startswith("resolved")}
                threads.append(current)
            continue
        tag = _THREAD_TAG.match(line)
        if tag and current is not None:
            current["projects"] += [x.strip().strip("`") for x in tag.group(1).split(",")
                                    if x.strip().strip("`")]
    return [t for t in threads if t["projects"]]


def split_sections(text):
    """Yield (heading, body) per `## ` heading. Content before the first
    heading is yielded under an empty heading, so nothing is silently lost."""
    parts = re.split(r"^## +(.*)$", text, flags=re.M)
    yield "", parts[0]
    for i in range(1, len(parts) - 1, 2):
        yield parts[i].strip(), parts[i + 1]


def load_vocabularies():
    """Taxonomy tags and people first-name tags, kept as SEPARATE sets so lint
    can say which vocabulary a tag failed. Also returns first
    names shared by more than one people.md entry (ambiguous as tags)."""
    taxonomy, people_counts = set(), {}
    if TAXONOMY.exists():
        for line in TAXONOMY.read_text(encoding="utf-8-sig", errors="replace").splitlines():
            if line.lstrip().startswith("|"):
                taxonomy.update(re.findall(r"`([a-z0-9-]+)`", line))
    if PEOPLE.exists():
        for heading, body in split_sections(PEOPLE.read_text(encoding="utf-8-sig", errors="replace")):
            if any(k in heading.lower() for k in NON_PEOPLE_SECTIONS):
                continue
            # The lookahead drops possessive bullets — "- **Priya's predecessor**"
            # in Unresolved identities is a placeholder for an unnamed person,
            # not a second person called Priya.
            # A first name is a run of letters in any script (accented letters
            # count), and may hold a hyphen or an apostrophe inside it
            # ("Bat-El", "Re'ut").
            # `(?![^\W\d_])` pins the name to its full run of letters, or the
            # `+` would give a character back to satisfy the last lookahead
            # and match "Priy" out of "Priya's".
            for m in re.finditer(r"^- \*\*([^\W\d_]+(?:[-'’](?!s\b)[^\W\d_]+)*)(?![^\W\d_])(?![’']s\b)", body, re.M):
                name = m.group(1).lower()
                people_counts[name] = people_counts.get(name, 0) + 1
    people = set(people_counts)
    ambiguous = {n for n, c in people_counts.items() if c > 1}
    return taxonomy, people, ambiguous


def collect_files():
    files = []
    for section in SECTIONS:
        base = ROOT / section
        if not base.is_dir():
            continue
        for p in sorted(base.rglob("*.md")):
            if any(part in EXCLUDE_DIRS or part.endswith("-gitignored")
                   for part in p.relative_to(ROOT).parts):
                continue  # *-gitignored/ folders are local-only, never indexed
            if p.name in EXCLUDE_FILES:
                continue
            if in_project_dir(p.relative_to(ROOT).parts):
                continue  # rendered in the Projects section instead
            files.append(p)
    return files


def main():
    global ROOT, INDEX, TAXONOMY, PEOPLE
    ap = argparse.ArgumentParser(description="Regenerate INDEX.md for a KB root.")
    ap.add_argument("--root", type=Path, default=ROOT,
                    help="KB root to index (default: this script's own repo)")
    ap.add_argument("--taxonomy", type=Path, default=None,
                    help="tag taxonomy file (default: <root>/procedures/meeting-tags-taxonomy.md)")
    args = ap.parse_args()
    ROOT = args.root.resolve()
    INDEX = ROOT / "INDEX.md"
    TAXONOMY = args.taxonomy or ROOT / "procedures" / "meeting-tags-taxonomy.md"
    PEOPLE = ROOT / "reference" / "people.md"

    taxonomy_tags, people_tags, ambiguous_people = load_vocabularies()
    warnings = []

    projects = collect_projects()
    thread_tags = []
    if (ROOT / OPEN_THREADS_REL).exists():
        thread_tags = parse_open_thread_tags(
            (ROOT / OPEN_THREADS_REL).read_text(encoding="utf-8-sig", errors="replace"))
    known_slugs = {pr["slug"] for pr in projects}
    for t in thread_tags:
        for slug in t["projects"]:
            if slug not in known_slugs:
                warnings.append(f"open thread tagged for unknown project '{slug}' — "
                                f"\"{t['title']}\" ({OPEN_THREADS_REL})")
    membership = {}  # rel path -> [project slug, ...]
    for pr in projects:
        fm = pr["fm"]
        if fm is None:
            warnings.append(f"missing frontmatter: {pr['rel']}")
            pr["fm"] = {}
        else:
            if not fm.get("summary"):
                warnings.append(f"missing summary: {pr['rel']}")
            if fm.get("scope") not in PROJECT_SCOPES:
                warnings.append(f"project scope '{fm.get('scope')}' not in "
                                f"{sorted(PROJECT_SCOPES)}: {pr['rel']}")
            if fm.get("status") not in PROJECT_STATUSES:
                warnings.append(f"project status '{fm.get('status')}' not in "
                                f"{sorted(PROJECT_STATUSES)}: {pr['rel']}")
            unknown = [t for t in fm.get("tags", [])
                       if t not in taxonomy_tags and t not in people_tags]
            if unknown:
                warnings.append(f"unknown tags (in neither taxonomy nor people.md) "
                                f"{unknown}: {pr['rel']}")
        for target in pr["canonical"]:
            if (ROOT / target).exists():
                membership.setdefault(target, []).append(pr["slug"])
            else:
                warnings.append(f"dangling canonical link '{target}' in project "
                                f"connective index: {pr['rel']}")
        for d in pr["drafts"]:
            if d["fm"] is None:
                warnings.append(f"missing frontmatter: {d['path']}")
                d["fm"] = {}
            elif d["fm"].get("status") != "draft":
                warnings.append(f"project draft without status: draft: {d['path']}")

    # Slugs must be unique across both roots: two folders sharing a slug would
    # share archive/projects/<slug>/ and produce an ambiguous "[project: <slug>]" marker.
    slug_locations = {}
    for pr in projects:
        slug_locations.setdefault(pr["slug"], []).append(pr["rel"])
    for slug, locs in sorted(slug_locations.items()):
        if len(locs) > 1:
            warnings.append(f"duplicate project slug '{slug}' in {len(locs)} locations "
                            f"({', '.join(sorted(locs))}) — project slugs must be unique; "
                            f"they share archive/projects/<slug>/ and make membership ambiguous")

    groups = {}  # folder rel-path -> list of entry dicts

    for p in collect_files():
        rel = p.relative_to(ROOT)
        folder = rel.parent.as_posix()
        text = p.read_text(encoding="utf-8-sig", errors="replace")
        fm = parse_frontmatter(text)
        entry = {"path": rel.as_posix(), "name": p.name, "fm": fm or {}}
        groups.setdefault(folder, []).append(entry)

        is_transcript = (fm or {}).get("type") == "transcript"
        in_inbox = rel.as_posix().startswith("inbox/")
        in_raw_queue = rel.as_posix().startswith("meeting-summaries/raw-transcripts-to-clean/")

        if in_inbox or (in_raw_queue and fm is None):
            pass  # waiting by design: no frontmatter expected until /process-inbox or /process-meeting handles it
        elif fm is None:
            warnings.append(f"missing frontmatter: {rel}")
        else:
            if not fm.get("summary") and not is_transcript:
                warnings.append(f"missing summary: {rel}")
            tags = fm.get("tags", [])
            unknown = [t for t in tags if t not in taxonomy_tags and t not in people_tags]
            if unknown:
                warnings.append(f"unknown tags (in neither taxonomy nor people.md) {unknown}: {rel}")
            ambig = [t for t in tags if t in ambiguous_people and t not in taxonomy_tags]
            if ambig:
                warnings.append(f"ambiguous person tag(s) {ambig} — first name matches multiple people.md entries: {rel}")
            for key in ("date", "updated"):
                v = fm.get(key)
                # spec (meeting-summary-output-format.md): "YYYY-MM-DD HH:MM", time optional
                if isinstance(v, str) and v and not re.match(r"^\d{4}-\d{2}-\d{2}( \d{2}:\d{2})?$", v):
                    warnings.append(f"partial/malformed {key} '{v}' (want YYYY-MM-DD[ HH:MM]): {rel}")

        if rel.as_posix().startswith("meeting-summaries/") and not re.match(r"^\d{6}-", p.name):
            warnings.append(f"filename violates YYMMDD-slug convention: {rel}")

        if not is_transcript and rel.as_posix().startswith("meeting-summaries/"):
            # count [?] separately in summary sections vs the embedded verbatim transcript
            summary_part, _, transcript_part = text.partition("\n## Raw Transcript")
            n = summary_part.count("[?]")
            if n:
                age_s = ""
                d = (fm or {}).get("date") or (fm or {}).get("updated")
                dm = re.match(r"^(\d{4})-(\d{2})-(\d{2})", d) if isinstance(d, str) else None
                if dm:
                    try:
                        days = (_date.today() - _date(*map(int, dm.groups()))).days
                    except ValueError:  # an impossible calendar date, such as 2026-12-32
                        days = 0
                    if days > 14:
                        age_s = f" — {days} days old, PAST the 2-week SLA"
                warnings.append(f"{n} unresolved [?] marker(s) for the owner to complete{age_s}: {rel}")
            m = transcript_part.count("[?]")
            if m:
                warnings.append(f"{m} [?] marker(s) inside the Raw Transcript (verbatim record): {rel}")

    lines = [
        "# Knowledge Base Index",
        "",
        "> Auto-generated by `scripts/build_index.py` — do not edit by hand.",
        "> Read this index first to locate knowledge, then open only the files you need.",
        "",
    ]

    if projects:
        lines.append("## Projects")
        lines.append("")
        ordered = sorted(projects, key=lambda pr: pr["fm"].get("updated") or "", reverse=True)
        ordered = sorted(ordered, key=lambda pr: _STATUS_RANK.get(pr["fm"].get("status"), 0))
        for pr in ordered:
            fm = pr["fm"]
            title = fm.get("title") or pr["slug"]
            meta = (f"scope: {fm.get('scope', '?')}, status: {fm.get('status', '?')}, "
                    f"owner: {fm.get('owner', '?')}")
            line = f"- [{title}]({pr['rel']}) ({meta})"
            if fm.get("summary"):
                line += f" — {fm['summary']}"
            tags = fm.get("tags", [])
            if tags:
                line += " `" + "` `".join(tags) + "`"
            lines.append(line)
            for d in pr["drafts"]:
                dline = f"  - [{d['fm'].get('title') or d['name']}]({d['path']}) *(draft)*"
                if d["fm"].get("summary"):
                    dline += f" — {d['fm']['summary']}"
                lines.append(dline)
            for o in pr["others"]:
                ofm = o["fm"] or {}
                oline = f"  - [{ofm.get('title') or o['name']}]({o['path']})"
                if ofm.get("summary"):
                    oline += f" — {ofm['summary']}"
                lines.append(oline)
            for t in thread_tags:
                if pr["slug"] in t["projects"]:
                    label = "open thread, resolved" if t["resolved"] else "open thread"
                    title = t["title"].replace("[", "(").replace("]", ")")
                    lines.append(f"  - [{title}]({OPEN_THREADS_REL}#{t['anchor']}) *({label})*")
        lines.append("")

    for folder in sorted(groups, key=lambda f: ([i for i, s in enumerate(SECTIONS) if f.split("/")[0] == s], f)):
        entries = groups[folder]
        listed = [e for e in entries if e["fm"].get("type") != "transcript"
                  or e["fm"].get("status") == "unprocessed"]
        transcript_count = len(entries) - len(listed)

        lines.append(f"## {folder}/")
        lines.append("")

        def sort_key(e):
            return (e["fm"].get("date") or e["fm"].get("updated") or "", e["name"])
        for e in sorted(listed, key=sort_key, reverse=True):
            fm = e["fm"]
            title = fm.get("title")
            if not title and e["path"].startswith("inbox/"):
                # inbox files have no frontmatter; surface their first heading
                m = re.search(r"^# (.+)$", (ROOT / e["path"]).read_text(encoding="utf-8-sig", errors="replace"), re.M)
                title = m.group(1) if m else None
            title = title or e["name"]
            date = fm.get("date") or fm.get("updated") or ""
            date_s = f" ({date})" if date else ""
            summary = fm.get("summary", "")
            tags = fm.get("tags", [])
            tags_s = " `" + "` `".join(tags) + "`" if tags else ""
            status_s = " **[unprocessed]**" if fm.get("status") == "unprocessed" else ""
            variant_s = f" *(variant: {fm['variant']})*" if fm.get("variant") else ""
            parts = f"- [{title}]({e['path']}){date_s}{status_s}{variant_s}"
            if summary:
                parts += f" — {summary}"
            parts += tags_s
            slugs = membership.get(e["path"])
            if slugs:
                parts += " **[project: " + ", ".join(slugs) + "]**"
            lines.append(parts)
        if transcript_count:
            lines.append(f"- *(+ {transcript_count} raw transcript(s) alongside their summaries — not listed)*")
        lines.append("")

    lines.append("## Lint")
    lines.append("")
    if warnings:
        lines.append("```")
        lines.extend(warnings)
        lines.append("```")
    else:
        lines.append("No issues — all files carry valid frontmatter, tags, and names.")
    lines.append("")

    INDEX.write_text("\n".join(lines), encoding="utf-8")
    print(f"INDEX.md written: {sum(len(v) for v in groups.values())} files indexed, "
          f"{len(projects)} project(s), {len(warnings)} lint warning(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
