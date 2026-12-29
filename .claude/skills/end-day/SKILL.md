---
name: end-day
description: Use when you end your workday — "end my day", "shutdown", "wrap up the day", "close out", or any ask to review the day and prepare tomorrow before signing off.
---

# End Day

A shutdown ritual, after Cal Newport: capture everything, update your tasks, set tomorrow, then say honestly that it is safe to close. That last line only works if capture was really complete, so never fake it.

## Steps

Run the steps **in order**. A step is skipped only if you say so, and every skip is named in the closing recap. When a step needs your answer, ask and wait for it. A step with nothing to ask runs straight into the next one.

1. **Inbox sweep.** List the files in `inbox/` and `meeting-summaries/raw-transcripts-to-clean/`, leaving out READMEs and attachment folders. Propose quick filings for the small items and file them on your approval. Leave anything heavier for `/process-inbox`. Waiting to file is fine. What matters is that everything is captured.
2. **Loose thoughts.** Ask: "Anything still in your head? Tasks, ideas, worries, half-decisions?" Save each answer with `/capture` at once; it writes without a proposal. Skip capture's own follow-up question, because step 5 covers these notes.
3. **Task states.** In `reference/sources.md`, find the row whose Role is `task board`. Then follow the one case that fits:
   - **Connected = yes:** read your open tasks through that tool's connector. Ask what moved, finished or got stuck. Propose each change (and any new task from step 2), and make it only after your approval for that item. If the connector does not answer, say so in one line and do the next case instead.
   - **Connected = no:** first write this line, every time: "Your task board is not connected to Claude." Then ask what moved, finished or got stuck, and give the updates as paste-ready text.
   - **No such row:** first write this line, every time: "No task board is set. Say 'add my task board' to add one." Then ask what moved, finished or got stuck, give the updates as paste-ready text, and carry on.

   Paste-ready text is one block with a line or two per task: the title, what changed, and a date only if you gave one.
4. **Calendar look ahead.** If a calendar connector is available, read the next two weeks. If not, ask you to look at your calendar and name anything in the next two weeks that needs preparation. For each one, offer `/prep-meeting` or `/capture`.
5. **Enrich the brain from today.** Find today's changes with the *What changed since a date* line of "How this brain is stored" in CLAUDE.md, using today's date. Read the new and changed notes, look back at this session, then run the checkpoint in `procedures/knowledge-enrichment.md`. Also propose new people and aliases for `reference/people.md` and new or garbled terms for the files under `reference/terminology/`, following each file's header rules. Do not ask again about a note whose checkpoint you already answered today. Give one list to judge, and write only what you approve.
6. **Priorities.** Propose the top 3 for tomorrow (or your next working day), and any change to the week list, for `members/you/priorities.md`. Base them on `## This week`, what happened today and, where it helps, the documents in `knowledge/strategy/`. If the file is still empty, say so and ask what matters; do not invent priorities. Write after your approval.
7. **Close.** Recap the steps as a checklist, one line each: ✓ done, → left for where, or ✗ skipped and why. Then save the run the way the *Save* line of "How this brain is stored" says, with the description `End-day <YYYY-MM-DD>`. If every loose end is now written somewhere you trust (inbox, task board or pasted text, priorities, open threads), end with: **"Everything is captured. It is safe to close."** If not, do not say it. Name exactly what is still open.

## Rules

- Propose before every write to the brain. The one exception is `/capture` in step 2.
- Nothing is written to an outside tool before your approval, item by item. Never make a change you were not asked to confirm.
- A question without an answer stays open. Never treat silence as a yes, and list it in the recap.
- Paste-ready text is not yet on your board. Say so in the recap.
- A run with honest ✗ lines is a good run. The closing line must be earned.
- Keep it light: start from `INDEX.md`, read only the sections you need, never read whole folders.
