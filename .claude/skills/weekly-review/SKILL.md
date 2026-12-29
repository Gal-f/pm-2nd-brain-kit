---
name: weekly-review
description: Use when running the periodic maintenance review of this brain — once a week, or when you ask for a health check, "what needs attention", or "run the review".
---

# Weekly Review

The maintenance engine: Claude does the remembering, you make the calls. Full SOP context: `procedures/kb-maintenance.md`.

**The first turn only reports and proposes.** Apart from regenerating `INDEX.md`, change no file before a yes.

## Steps

Run `python3 scripts/build_index.py` first (or `bash scripts/python.sh scripts/build_index.py` if `python3` does not run), then build a short report:

1. **Queues vs SLA** — count the files in `inbox/` (minus README) and the files in `raw-transcripts-to-clean/` (minus README); flag items older than 1 week. The clock: transcripts age from their filename meeting date (`YYMMDD-`); inbox items from their capture timestamp (`YYMMDD-HHMM-`). List each queue with a file search for `inbox/*` and for `meeting-summaries/raw-transcripts-to-clean/*` (a transcript can be `.md`, `.txt`, `.vtt` or `.srt`), leaving out the README in each. An empty queue is a result, not an error.
   Both queues are always in scope — don't skip or discount aging items even if they were previously deferred; flag every item past SLA every run.
2. **Lint** — the `## Lint` section of `INDEX.md`: list each warning, including unresolved `[?]` markers awaiting you.
3. **Staleness** — knowledge .md files in `knowledge/strategy/` and `knowledge/insights/` (skip READMEs) untouched for 30+ days, judged primarily by frontmatter `updated:`/`date:`, secondarily by the **What changed since a date** field of "How this brain is stored" in CLAUDE.md: ask "still current, update, or archive?"
4. **Open threads** — entries in `reference/open-threads.md` with last-seen older than 3 weeks: "still open? escalate? resolved?"
5. **Reference rebuild** — if the last full rebuild of `people.md`/`terminology.md` is older than a month, propose a rebuild. The date is the `Last full rebuild:` line in the file's header (add or update it when you rebuild). With no such line, propose one only if the brain has meeting notes older than a month.
6. **Storage checks** — run what the **Weekly review storage checks** field of "How this brain is stored" lists, and report what you find. If it says none, skip this step.
7. **Semantic lint (opt-in, interactive only)** — when you ask for it (or answer yes to the offer), scan the knowledge files changed since the last review — found with the **What changed since a date** field, from the date of the last review, or eight days back when that date is not known — plus their directly related `knowledge/` docs (shared tags/threads) — for: contradictions against existing pages, claims a newer source has superseded, and orphaned syntheses no note points at. Present findings as a **judgment list** (never auto-edit). Scope to changed files only — this is a read-heavy pass, so it stays token-bounded and never runs unattended.
8. **Enrichment flywheel (backstop + cross-note patterns)** — find the content notes created/changed since the last review **with the What changed since a date field, never by queue folder** (directly-filed notes never sit in a queue), from the same date as step 7, excluding `INDEX.md`, `archive/`, `.claude/`, `procedures/`, `reference/` and READMEs. Then run both lenses of section 4 of `procedures/knowledge-enrichment.md` over that set: (a) **per-note backstop** — its candidates test on each note (undistributed knowledge → knowledge-folder update / open thread / paste-ready task or ticket text?); (b) **cross-note patterns** — themes recurring across ≥2 of the changed notes with no `knowledge/` synthesis covering them, feeding **any** of the five knowledge folders (`product`, `domain`, `strategy`, `competition`, `insights`), not just insights. Output = one gated **judgment list**, propose-then-file. **Unattended runs: list the changed-note set as "pending enrichment scan" at the top of the report and stop** — the analysis itself is attended-only (read-heavy, and the outcome is all judgment calls anyway).

Present the report compactly (counts + top items, not walls of text). Then work through fixes **interactively** — propose, get approval, execute (with no choice dialog, ask in plain chat text). Offer `/process-inbox` if queues are non-empty. Finish by saving whatever was fixed, the way "How this brain is stored" says (**Save**).

## Rules

- Report first, fix second — never silently "clean up".
- If running unattended (scheduled) and nobody is responding, produce the report and regenerate `INDEX.md`, nothing else. Never file or archive knowledge files unattended; those are judgment calls, listed at the top of the report for you.
