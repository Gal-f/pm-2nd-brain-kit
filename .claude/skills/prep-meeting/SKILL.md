---
name: prep-meeting
description: Use before you meet someone or discuss a topic — "prep me for my meeting with Priya", "brief me on delivery alerts before the sync", "what do I need to know before talking to Tomas".
---

# Prep Meeting

One-page brief from accumulated knowledge, token-efficiently.

## Steps

1. Parse the ask: person(s) and/or topic. If neither is clear, ask one question.
2. **Person context** — their entry in `reference/people.md`: role, team, what they own, relationship to your work.
3. **History** — scan `INDEX.md` (never bulk-read folders) and pick the 3-5 most relevant items: when both person and topic are given, prefer person∩topic matches, then topic-central, then person-adjacent (note absences/adjacency inline). Include non-meeting knowledge docs (`type: insight`/strategy) that are central to the topic, and glance at `inbox/` filenames/titles for fresh unfiled thoughts on it. Read only the selected files, and only their summary, decisions, action-items, open-questions, and disagreements sections (header names vary — e.g. "## Key Decisions").
4. **Open threads** — check `reference/open-threads.md` for entries involving this person/topic, plus the open-questions sections just read.
5. **Live context** (only when the topic is active dev work, or you ask): if `reference/sources.md` has a row for your product development tool or wiki with Connected to Claude = `yes`, pull current items; otherwise skip this part and say so in one line.
6. Deliver the brief, one page max:
   - **Who** (if person-focused): role, owns, canonical name + misheard aliases (useful in live transcription)
   - **Where things stand**: 3-6 bullets from recent meetings, most recent first
   - **Unresolved**: open threads and unanswered questions involving them
   - **Suggested agenda**: 2-4 questions worth raising, derived from the unresolved items and open action items

## Rules

- Read-only — this skill files nothing. If prep surfaces something worth capturing, offer `/capture`.
- Every claim in the brief cites the file it came from (or the live system).
- If the person isn't in `people.md`, say so and offer to add them (propose-then-file).
