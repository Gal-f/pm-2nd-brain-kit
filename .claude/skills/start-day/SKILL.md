---
name: start-day
description: Use when you start your workday — "start my day", "morning brief", "good morning", "what's on my plate today", or any ask for a daily overview of tasks and priorities.
---

# Start Day

A one-page morning brief from your priorities, your queues, your open threads and your task board, then a short triage, so the day starts decided and not only informed.

## Steps

Gather each source on its own. A source that fails never blocks the brief: it becomes one line, "skipped: <source> (<reason>)".

1. **Priorities.** Read `members/you/priorities.md`: this week, the next day's top 3, and any `## Postponed` line dated today or earlier. Text inside HTML comments is not an item. If the file has no items (still the empty template) or is missing, say so in one line and offer to fill it. Do not invent priorities.
2. **Open threads.** Read the `## Open` section of `reference/open-threads.md`. Show the threads that are due (a date in them is today or past) or stale (last seen more than 3 weeks ago), and count the rest.
3. **Queues.** List the files in `inbox/` and `meeting-summaries/raw-transcripts-to-clean/`, leaving out READMEs and attachment folders. Give each count and the age of the oldest item. Flag items older than 1 week. A transcript ages from its meeting date, an inbox item from its capture date.
4. **What changed since yesterday.** Use the *What changed since a date* line of "How this brain is stored" in CLAUDE.md, with yesterday's date (after a weekend or a break, your last working day). Summarize in a few lines.
5. **Tasks.** In `reference/sources.md`, find the row whose Role is `task board`. Then follow the one case that fits:
   - **Connected = yes:** read your open tasks through that tool's connector. Only read. Show due and overdue tasks first. If the connector does not answer, skip the source and say so in one line.
   - **Connected = no:** say in one line that your task board is not connected to Claude, and skip the source.
   - **No such row:** write this line in the brief, every time: "No task board is set. Say 'add my task board' to add one." Then carry on.
6. **Deliver the brief**, one page at most, in this order:
   - **Top 3 today:** a suggestion, each with a one-line why. Take it only from your written priorities, postponed items now due, and tasks due or overdue. Fewer than three is fine. If there is nothing to take it from, leave it out.
   - **Priorities:** the week, plus postponed items now due.
   - **Tasks:** from your board, or the one line from step 5.
   - **Queues:** counts, ages, and what is late.
   - **Open threads:** due and stale headlines.
   - **Since yesterday:** what changed in the brain.

   Say where each line came from. An empty source gets one short line, not filler.
7. **Triage.** Offer these for the items shown, and apply each one as soon as you say so, without a second proposal:
   - **Postpone:** add a line under `## Postponed` in `members/you/priorities.md`, in the format its comment shows. For a line that came due, move its date or remove it.
   - **Backlog:** write a note in `inbox/` in the `/capture` format that names the item.
   - **Reprioritize:** edit `## This week` or the top 3.
   - **Leave** it as it is.

   Then save the triage edits the way the *Save* line of "How this brain is stored" says, with the description `Start-day triage`.

## Rules

- The brief only reads. The only writes are your triage choices and a priorities file you asked to fill, in `members/you/priorities.md` and new `inbox/` notes.
- Nothing is written to any outside tool from this skill without your approval. Task states are updated in `/end-day` or by you.
- When you fill an empty priorities file, ask for this week's focus and today's top 3, and write your own words.
- Report gaps honestly. Every skipped or failed source is named. Never pad a section with likely-sounding content.
- Keep it light: read only the files and sections listed, and never read whole folders.
- If something worth keeping comes up in the conversation, offer `/capture`.
