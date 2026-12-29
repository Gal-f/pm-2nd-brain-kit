# Raw Transcripts Queue

Drop meeting transcripts here while they wait to be processed. Start each file's name with the meeting date, as year, month, day: `261225-roadmap-sync.md`. A `.md`, `.txt`, `.vtt` or `.srt` file works, and it needs no frontmatter.

Process a file with `/process-meeting`, which puts the verbatim transcript inside the meeting note. Then retire the source file the way "How this brain is stored" in CLAUDE.md says. Aim to summarize each meeting within a week; `/weekly-review` flags the late ones.

A folder here named `attachments-gitignored/` can hold meeting attachments. It is not indexed and is not part of the queue.
