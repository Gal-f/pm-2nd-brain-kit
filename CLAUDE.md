# CLAUDE.md

This file tells Claude Code how to work in this folder.

## What this folder is

The second brain of ⟨your name⟩, ⟨your role⟩ at ⟨your company⟩. This is not a codebase: it is a
markdown operating system for capturing day-to-day knowledge (meeting notes, thoughts, decisions,
who's who, vocabulary) and reusing it in product work. The content is the product: accuracy,
findability and consistent indexing matter most.

## How this brain is stored

Written by `/setup-brain`. If you move the folder or start using Git, run `/setup-brain` again; it
rewrites this section and nothing else. Every skill follows this section wherever it saves,
archives or removes a file, or asks what changed.

**Storage: local folder, no Git.**

- **Save:** a file you wrote is saved. There is nothing to commit. Never run a git command in this
  folder, and never run `git init`.
- **Archive a superseded file:** move it to `archive/`. Never delete it.
- **Retire a processed raw transcript:** once its text is verified inside the note, move it to
  `archive/raw-transcripts/` (create the folder first).
- **What changed since a date:** use the files' modified dates
  (`find . -name '*.md' -newermt <YYYY-MM-DD>`), leaving out `INDEX.md`, `archive/` and `.claude/`.
- **Weekly review storage checks:** none.
- **Undo:** there is no version history here. The rule "never delete or overwrite without
  confirmation" is the only safety net; never skip it.

## Structure

- `INDEX.md`: auto-generated map of the whole brain (`scripts/build_index.py`). A hook rebuilds it
  when a session starts and every time Claude saves a markdown file; with Git, also on every
  commit. To find knowledge, read INDEX.md first and open only the matching files; never bulk-read
  folders.
- `inbox/`: frictionless capture drop zone; anything goes, filed later by `/process-inbox`.
- `meeting-summaries/`: one file per meeting, named `YYMMDD-topic-slug.md`, with the verbatim
  transcript embedded in a `## Raw Transcript` section at the bottom (search reads sections, not
  whole files, so this costs no context). `raw-transcripts-to-clean/` is the queue of transcripts
  awaiting processing: process with the `process-meeting` skill, then retire the source the way
  "How this brain is stored" says.
- `knowledge/`: what the brain distils. `insights/` (cross-meeting syntheses by theme, the product
  of the brain), `product/`, `domain/`, `strategy/`, `competition/` (competitors and how you
  position against them).
- `reference/`: living indexes. `people.md` (who's who plus speech-to-text misspellings),
  `terminology.md` (glossary index; terms live in per-domain files under `terminology/`, load only
  the relevant domains), `open-threads.md` (unresolved cross-meeting questions), `sources.md` (what
  lives in which external system). Each embeds its own maintenance rules in its header; follow them.
- `procedures/`: how this brain operates: `meeting-tags-taxonomy.md` (the controlled tag vocabulary),
  `kb-maintenance.md` (the maintenance SOP), `knowledge-enrichment.md` (the post-filing checkpoint),
  `meeting-summary-output-format.md` (the note template), `design-decisions.md` (dated log of why
  things are the way they are; append, never rewrite).
- `members/⟨you⟩/`: `preferences.md` (written by `/setup-brain`: your name, operating system and
  the Python command that runs here) and your priorities file, read by `/start-day` and `/end-day`.
- `archive/`: superseded docs, moved here and never deleted; excluded from INDEX.md.

## Conventions

- Every knowledge file carries YAML frontmatter with at least `title`, `type`, `date` (or `updated`),
  `tags` and a one-line `summary:` (this powers INDEX.md). Meeting notes also carry `participants`,
  `topics`, `terminology`; their `type` is the Meeting Type tag from the taxonomy. Other docs use
  `type`: strategy | product-knowledge | domain-knowledge | competition | procedure | reference |
  insight.
- Tags come from `procedures/meeting-tags-taxonomy.md`: exactly one Meeting Type tag plus any
  applicable Product / Domain / Topic / Output tags. A genuinely new tag goes into the taxonomy first.
- Before summarizing any meeting, load `reference/people.md` and `reference/terminology.md`, then the
  `reference/terminology/` domain files matching the meeting's topics (they resolve garbled names and
  prevent re-explaining known terms). Afterwards, update them with new people, terms and misheard
  aliases per their embedded rules.
- Notes are written in ⟨note language⟩; meetings happen in ⟨meeting languages⟩. Transcripts are
  never translated or normalised. Preserve names and terms in their original script as aliases.

## Working rules

- **INDEX-first retrieval.** Read `INDEX.md` and open only the files that match. Its Lint section is
  the standing maintenance to-do list. When a search term doesn't hit, expand it with aliases and
  known speech-to-text mishearings from `reference/people.md` and the `reference/terminology/` files
  before concluding the brain has nothing.
- **Report gaps honestly.** When the brain genuinely has nothing on a question, say so explicitly
  rather than synthesizing plausible-sounding content around the gap. An unflagged gap reads as an
  answer.
- **Propose before filing.** When new knowledge arrives (a transcript, an insight, a document),
  propose the target folder, filename, tags and any reference-file or taxonomy updates, and wait for
  confirmation before writing. A direct instruction ("save this to X") needs no re-confirmation.
  Exception: `/capture` writes to `inbox/` immediately; that is its point.
- **Never duplicate external systems.** Content that lives in ⟨your wiki⟩, ⟨your product development tool⟩,
  ⟨your task tool⟩ or ⟨your chat⟩ stays there. Store a pointer (see `reference/sources.md`) plus
  your own synthesis only, and fetch live when needed. When answering questions, search this brain
  and, where you have connected them, those systems, and attribute which source each claim came from.
- **Never write to an outside tool without approval.** Before creating or changing anything in
  another system (a ticket, a task, a page, a message), show the exact text and wait for the
  owner's approval.
- **Never delete or overwrite knowledge files without confirmation.** Superseded docs move to
  `archive/`, the way "How this brain is stored" says.
- **The owner's own thinking is first-class; synthesis evolves by append or supersede.**
  Agent-synthesized content never lands under `knowledge/` without the owner's explicit judgment, and
  the owner's own words (captures, braindumps) are preserved rather than paraphrased away. Synthesis
  docs grow by appending or superseding sections, never by wholesale regeneration.
- **Privacy.** ⟨What must never leave this folder: raw transcripts, …⟩ Summaries may be shared;
  transcripts are not.
- **Write the owner's way.** When drafting a spec, a user story, ticket text or anything else meant
  to leave the brain, follow the "How I write" section of `members/⟨you⟩/preferences.md` when it
  has one.
- **Session wrap-up.** At the end of any substantive work session, propose durable insights worth
  filing (to `knowledge/insights/` or `inbox/`) before finishing.
- **Test skills cold before deploying.** Any new or edited skill in `.claude/skills/` gets executed by
  a fresh session working from the skill file alone, with a realistic ask that never says it is a
  test; fix the confusions it hits before it ships.
- **Save when a piece of work is complete**, the way "How this brain is stored" says.

## Skills

- `/capture`: instant capture of a thought or snippet into `inbox/`.
- `/process-inbox`: file inbox items and raw transcripts (propose-then-file).
- `/process-meeting`: turn a transcript into a structured note with the transcript embedded.
- `/prep-meeting`: one-page brief before meeting a person or topic; every claim cites its source.
- `/weekly-review`: the maintenance engine: queues, lint, staleness, stale threads, save.
- `/setup-brain`: the setup check and the first-evening questionnaire. It writes "How this brain is
  stored" and generates your reference files. Safe to run again.
- `/start-day`: morning brief: priorities, queues, open threads and, if `reference/sources.md` names
  your task board and that tool is connected, your open tasks.
- `/end-day`: shutdown ritual: inbox sweep, loose thoughts, task updates (made on your board when
  it is connected, paste-ready text when not), tomorrow's priorities.

## Commands

    python3 scripts/build_index.py    # regenerate INDEX.md by hand; normally automatic (session start, every save)
    bash scripts/python.sh scripts/build_index.py    # the same, when `python3` does not run (some Windows setups)
