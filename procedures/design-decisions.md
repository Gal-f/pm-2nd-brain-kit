---
title: "Design Decisions"
type: procedure
updated: "2026-12-25"
tags: []
summary: "Dated log of why this brain works the way it does. Append, never rewrite."
---

# Design Decisions

A log of why things are the way they are, so that later sessions do not argue the same points again. **Append, never rewrite.** To change a decision, add a new entry that names the one it replaces. Newest entries go at the bottom.

## Entry format

```markdown
## YYYY-MM-DD: Short title of the decision

**Decision:** what was decided, in one or two sentences.
**Why:** the reason, including what you tried or saw.
**Not chosen:** the other options, and why not.
**Replaces:** the earlier entry, if any.
```

## 2026-12-25: Index-first retrieval

**Decision:** to find knowledge, read `INDEX.md` first and open only the files that match. Never read whole folders.
**Why:** the index is generated from each file's one-line `summary`, so a search stays cheap as the brain grows.
**Not chosen:** reading folders in bulk (slow, and it fills the context with files that do not matter); an index kept by hand (it goes stale).

## 2026-12-25: One file per meeting, transcript at the bottom

**Decision:** each meeting is one file. The summary is at the top and the verbatim transcript is in a `## Raw Transcript` section at the end.
**Why:** the source stays next to the summary and can be checked. A search reads sections, not whole files, so the transcript costs no context.
**Not chosen:** separate summary and transcript files, which drift apart and clutter the index.

## 2026-12-25: Hooks are versioned in the folder

**Decision:** the hooks that rebuild the index are files in this folder (`.claude/settings.json` and `scripts/git-hooks/`).
**Why:** they travel with the brain, can be read and changed like any other file, and can be switched on again on a new computer.
**Not chosen:** hooks set up by hand on each computer, which nobody remembers to repeat.

## 2026-12-25: Git is optional, with one storage section in CLAUDE.md

**Decision:** the brain works in a Git repository, a local folder or a cloud folder. One section of CLAUDE.md, "How this brain is stored", says how to save, archive and find changes. Every skill follows it.
**Why:** not everyone uses Git. Keeping the differences in one place means no other file has to change.
**Not chosen:** a second version of the brain for people without Git; a script that rewrites the skills during setup.
