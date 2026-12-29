---
title: "Knowledge-Enrichment Checkpoint"
type: procedure
updated: "2026-12-25"
tags: []
summary: "The checkpoint that runs after filing: when it fires, what counts as a real candidate, the three-option menu and how skipping works."
---

# Knowledge-Enrichment Checkpoint

The brain should learn from almost every entry point, not only file the text. This file is the one place that holds the checkpoint logic. Skills point here and do not keep their own copy.

## 1. When it fires

**After the skill's main job is fully done. Never before, never in the middle.**

- `/capture`: the note is in `inbox/` and saved.
- `/process-meeting`: the meeting note is written and the people, terminology and open-thread updates are done.
- `/process-inbox`: the item or transcript is in its permanent home. Its own distribution step is this checkpoint. Do not run it twice.
- `/end-day`: over the notes created or changed today.
- `/weekly-review`: over everything created or changed since the last review (the backstop, section 4).

The order matters. Capture stays instant and your train of thought is not broken. Answer when you have time, or skip and lose nothing.

## 2. The candidates test: no candidates, no question

Before asking anything, check whether the new content really calls for a follow-up. A question after every filing is wrong. Offer an option only when its test passes.

| Option | A real candidate exists when… |
| --- | --- |
| A knowledge folder | A claim updates, contradicts or clearly extends a document under `knowledge/`, or a theme now shows up in two or more notes and no synthesis covers it. Not: content already fully captured in the note. |
| An open thread | A question, dispute or blocker with no owner came up, or there is new information on an existing thread. |
| Ticket or task text | A concrete, scoped development ask came up (feature, bug, improvement) with enough detail to draft it, or a clear action item of your own ("confirm X", "send Y"). |

If no test passes, **say nothing and finish.** Silence is the correct result, not a missed step.

At `/capture` time, judge from the captured text and what the session already knows. Do not read or search the brain for the test. Capture must stay fast. When in doubt, stay silent. The weekly review catches it.

Before you offer an open thread, search `reference/open-threads.md` for the same subject, so you add to a thread and do not open a second one.

## 3. The menu

When at least one test passes, ask **one multi-select question**. List only the options that passed, each with one line that says exactly what would happen. For example: "append a section on delivery alerts to `knowledge/product/parcelry-alerts.md`", not "enrich product knowledge".

- **(a) A knowledge folder.** Propose an append or supersede update, or a new file, in one of the five: `knowledge/insights/`, `knowledge/product/`, `knowledge/domain/`, `knowledge/strategy/` or `knowledge/competition/`. Show it before writing it. Never rewrite an existing document wholesale (see `kb-maintenance.md`). At `/capture` the target is a guess, so say "likely".
- **(b) An open thread.** Follow the rules in the header of `reference/open-threads.md`. Propose, then file.
- **(c) Ticket or task text.** Draft paste-ready text for your product development tool or task tool: a title, a short description with the context, an owner and a date only if they were stated, and the path of the source note. You paste it yourself. The checkpoint writes to no outside system.

One piece of content can match several options. A decision can be worth an insight and a follow-up task.

Nothing is written for an option you did not choose.

## 4. Skipping is always safe

A skipped, dismissed or unanswered checkpoint is caught by the next `/weekly-review`. It finds the notes created or changed since the last review with the *What changed since a date* line of "How this brain is stored" in CLAUDE.md, not by looking in the queue folders. Notes filed directly never sit in a queue.

The review looks at that set in two ways:

1. **Note by note.** Run the test in section 2 on each. Did its knowledge get where it belongs?
2. **Across notes.** Look for themes that repeat in two or more of them and have no synthesis under `knowledge/`. A recurring product behavior goes to `product/`, a strategic tension to `strategy/`, background to `domain/`, a competitor fact to `competition/`, a realization across meetings to `insights/`.

Both produce one list that you judge. The checkpoint is the fast path, not the only path.

## 5. The line a skill carries

A skill that files knowledge carries only this line:

> After completing the primary task, run the checkpoint in `procedures/knowledge-enrichment.md`.

The tests and the menu live here. To change how enrichment behaves, edit this file.
