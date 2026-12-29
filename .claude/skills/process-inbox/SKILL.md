---
name: process-inbox
description: Use when filing accumulated knowledge — items in inbox/ or transcripts in raw-transcripts-to-clean/ — into permanent homes; triggers include "process my inbox", "clean the backlog", "file these notes", or the weekly review finding queued items.
---

# Process Inbox

Batch-file queued knowledge with propose-then-file discipline.

## Steps

1. List every file in `inbox/` and every file in `meeting-summaries/raw-transcripts-to-clean/` (a transcript can be `.md`, `.txt`, `.vtt` or `.srt`), excluding README.md in both. Report counts. If both are empty, say so and stop.
2. **Inbox items** — for each, read it and propose ONE of these (prefer A — merging beats file sprawl):
   - **A. Merge** into an existing file (a document in one of the five folders under `knowledge/`, or `reference/open-threads.md`): name the target file + section, and bump its `updated:` field.
   - **B. New file**: destination folder + filename (per CLAUDE.md conventions) + frontmatter (`title`, `type`, `date`, `tags` from `procedures/meeting-tags-taxonomy.md` — non-meeting items use the Product/Domain/Topic dimensions and skip Meeting Type — and a one-line `summary`).

   Either way, list any `people.md` / `terminology.md` / `open-threads.md` updates. **This distribution pass is the enrichment checkpoint of `procedures/knowledge-enrichment.md`** — apply its candidates test. Its menu has three options: a knowledge folder (`insights`, `product`, `domain`, `strategy` or `competition`) · an open thread · paste-ready task or ticket text. So an item can also yield text for your product development tool or task tool on top of its A/B filing. Don't run the checkpoint a second time after filing.
3. **Transcripts** — do NOT summarize them inline, and do NOT start processing yet — this step only adds to the proposal. Files >20KB: propose one per sitting. Processing (after confirmation) = invoke the `process-meeting` skill (it embeds the verbatim transcript into the note — one file per meeting), verify the transcript is in the note, then check the source transcript has left the raw queue; if it is still there, retire it the way "How this brain is stored" in CLAUDE.md says (**Retire a processed raw transcript**). The invoked skill closes with the enrichment checkpoint from `procedures/knowledge-enrichment.md`; **verify it ran** — if the run skipped it, run the checkpoint yourself over the new note before moving on (this is what keeps meeting knowledge from staying locked in the note).
4. **Propose every move first, and write nothing before a yes** (batch approval is fine; with no choice dialog, ask in plain chat text). The proposal says which inbox items leave the inbox once filed. Then execute: write files, carrying your own words over verbatim, move each filed inbox item to `archive/inbox/` (create the folder first; nothing is deleted), update reference files.
5. Run `python3 scripts/build_index.py` (or `bash scripts/python.sh scripts/build_index.py` if `python3` does not run), confirm the lint section didn't gain new warnings, and save your work the way "How this brain is stored" says (**Save**).

## Rules

- Propose-then-file: nothing is written before you confirm (see CLAUDE.md).
- New tag needed? Add it to the taxonomy file first, in the same confirmation.
- An inbox item that is stale/no longer relevant: propose archiving it (**Archive a superseded file** in "How this brain is stored") rather than silently deleting.
