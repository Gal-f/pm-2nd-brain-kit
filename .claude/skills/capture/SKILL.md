---
name: capture
description: Use when you want to quickly save a thought, insight, link, or pasted snippet without deciding where it belongs — "capture this", "note this", "remember this for later", or any mid-work idea that shouldn't interrupt the current task.
---

# Capture

Get it out of your head in five seconds. Speed beats structure — filing happens later via `/process-inbox`.

## Steps

1. Take the content exactly as given (argument text, pasted block, or the thing just discussed if you say "capture that").
2. Get a timestamp: `date +%y%m%d-%H%M`.
3. Write it to `inbox/<timestamp>-<3-5-word-slug>.md` **immediately — no questions, no proposal** (this is the one sanctioned exception to the propose-before-filing rule):

```markdown
# <short title>

<content verbatim>

---
Context: <one line — what you were doing when this came up; omit this line entirely if unknown>
```

4. Save your work the way "How this brain is stored" in CLAUDE.md says; if it asks for a commit message, use `Capture: <short title>`.
5. Confirm in one line: `Captured → inbox/<filename>`. Then continue straight to step 6 — do not end your turn here.
6. **Enrichment checkpoint (after the confirm line, never before):** run the post-filing checkpoint from `procedures/knowledge-enrichment.md` — read that file once per session if you haven't already (loading the rule itself doesn't violate the no-reads speed contract below; researching the capture's topic still does) — evaluate from context alone (no file reads or searches on the topic; the speed contract holds), and only if a real candidate exists, ask its one multi-select question (as plain chat text if there is no choice dialog). **Silence is the normal outcome** — most captures warrant nothing; a skipped or unanswered question loses nothing (the weekly review catches it).
7. Only if you seem done with your main task, optionally add: where it would be filed permanently. Filing is `/process-inbox`'s job.

## Rules

- The body stays verbatim — never rewrite, trim, or summarize it (the `# title` you write is the only summarizing allowed).
- Inbox files deliberately carry **no YAML frontmatter** — they're pre-triage; `/process-inbox` adds structure. The index linter exempts `inbox/`.
- Never file directly to a permanent folder from this skill, and don't read other files first — speed is the contract. (Step 6's checkpoint is allowed since it doesn't override this: step 6 runs after the capture is safely saved and works purely from what's already in context — the one exception is a one-time-per-session read of `procedures/knowledge-enrichment.md` itself, which loads the rule, not the topic.)
