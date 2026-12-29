---
title: "Meeting Summary Output Format"
type: procedure
updated: "2026-12-25"
tags: []
summary: "The meeting-note template: frontmatter fields, section rules, file naming, attachments and language rules used by process-meeting."
---

# Meeting Note Output Format

The single source of truth for the format of a meeting note. The `process-meeting` skill reads this file before it writes a note.

## Output format

Generate markdown with YAML frontmatter. **The frontmatter is what gets indexed without reading the body. It must be accurate and complete, because bad frontmatter makes the meeting invisible to later searches.**

```markdown
---
title: "[Concise meeting title, 4-8 words]"
type: "[meeting type, from the taxonomy]"
date: "[YYYY-MM-DD HH:MM. Leave out the time if it is unknown; the date is required]"
participants: [Name1, Name2, Name3]
topics:
  - Topic headline (1-6 words)
  - Topic headline (1-6 words)
tags: [product, domain, topic, output, participant-names-lowercase]
summary: "[One sentence, max ~25 words: what the meeting covered and its key outcome. Shown in INDEX.md.]"
terminology: [Term1, Term2, Acronym1]
---

# [Same title as frontmatter]

## Summary

2-3 sentences: what the meeting was about and what was achieved.

## Topics

Quick-scan index, one line each, no elaboration. A reader should find the meeting by topics alone, without reading the body.
- Topic headline 1
- Topic headline 2

## Chapters

| Time  | Chapter | One-line summary |
|-------|---------|------------------|
| 00:00 | ...     | ...              |
| 12:30 | ...     | ...              |

(If the transcript has no timestamps, omit the Time column and list the chapters in order.)

## Terminology

| Term | Definition |
|------|------------|
| ABC  | Definition inferred from how the term was used. Flag uncertain ones with `[?]`. |

(Acronyms go here too. Do not create a separate acronym section. Omit the whole section only if no domain terms appear.)

## Key Decisions

- A decision that was made. Attribute it to the speaker when the transcript makes it clear (e.g. "— Priya").

## Action Items

- [ ] Action (Owner: Name, if stated). Includes follow-ups and next steps. There is no separate next-steps section.

## Open Questions

- A question raised and left unresolved.

## Disagreements

(Only if present.) Positions that did not converge, with attribution when available.

## Parking Lot

(Only if present.) Items explicitly raised and deferred to a later time or meeting.

## References

(Only if present.) Tickets, documents, customers, products, earlier meetings, code areas mentioned. Only what was actually said. Do not invent ticket IDs or links.

## Attachments

(Only if attachments were provided.) One line per attachment: an embedded relative link and a one-line description of what it shows.
- ![Slide 4: delivery alerts timeline](attachments/261103-delivery-alerts-kickoff/timeline-slide4.png): timeline shown while the release order was discussed.

## Detailed Notes

A chronological account, in the order things were discussed. This is the deep record: keep every substantive point. Quote verbatim when the exact wording matters (commitments, customer language, strong claims). Attribute statements to speakers when the transcript supports it. Flag anything uncertain with `[?]`, and unintelligible passages with `[inaudible]`.

## Raw Transcript

[The full original transcript, verbatim, timestamps intact. Never re-typed, translated or normalised.]
```

## Section order

Index first: `Summary`, `Topics` and `Chapters` sit at the top, so the file can be navigated without reading it all. Then the high-value extracts (Key Decisions, Action Items, Open Questions), then the optional sections, then the Detailed Notes, and last the raw transcript as the source of truth.

## Required and optional sections

**Always present:** frontmatter (including `summary`), title, Summary, Topics, Chapters, Terminology (unless there really are no terms), Key Decisions, Action Items, Open Questions, Detailed Notes, Raw Transcript.

When a meeting produced no decisions, action items or open questions (a talk, a knowledge-transfer session), keep the header and write exactly one italic line: *None in this meeting.* You may add the reason in the same line (*None in this meeting — knowledge-transfer session.*). Never drop the header and never pad the section. The header says it was checked. The line says what was found.

**Only when present in the meeting:** Disagreements, Parking Lot, References, Attachments, speaker attribution, verbatim quotes. An `## Assumptions` section, just before Detailed Notes, appears only when `/process-meeting` used its own defaults because nobody answered its checkpoint; it lists them. Leave the section out rather than writing "none". A missing section means it did not come up.

## Frontmatter rules

**type:** the single Meeting Type tag from the taxonomy (`demo`, `onboarding`, `strategy`, `feature-sync`, `architecture`, `customer-session`, `prep-debrief`, `one-on-one`, `talk`). Pick exactly one, the closest fit. The same value must appear in `tags`. Do not use a type outside the taxonomy. If none fits well, choose the nearest and say so.

**date:** `YYYY-MM-DD`, with `HH:MM` if known. A transcript rarely states it. Use the date you were given, or the transcript file's modified time, and ask if neither is available.

**topics:** 1-6 words each, 3-8 in total. These are the primary index.

**tags:** from the taxonomy. Exactly one Meeting Type tag, plus any number of Product, Domain Knowledge, Topic and Output tags. Add each participant's first name in lowercase, as it appears in `reference/people.md`, as a tag.

**summary:** one sentence, max ~25 words, and specific ("Decided X; scoped Y; Z left open", not "Meeting about testing"). `INDEX.md` shows this line, so it must let a reader decide whether to open the note.

**terminology:** term names only (e.g. `[POD, DSP, geofence]`). Full definitions go in the table.

**participants:** every person who spoke or was named as attending. Use first names unless full names are clearly stated. A name that only comes up in conversation is not a participant.

## Body rules

**Terminology matters most in onboarding meetings.** Try to define every acronym and special term from how it is used. If the meaning is not clear, still list the term and mark the definition `[?]` so the owner can fill it in. Never drop a term silently. A term the owner already explained uses their definition, without `[?]`.

**Flag uncertainty in line.** Put `[?]` right next to anything you are unsure about, and `[inaudible]` where the audio or text was unintelligible. Do not smooth over gaps.

**Do not editorialize or guess.** Decisions, action items and references come only from what was said. Label an implied decision as "implied". Leave an action item's owner blank if none was stated. Never invent ticket IDs, links or attributions.

**Quotes:** paraphrase by default. Quote only when the exact wording carries weight.

**Label details that come from an attachment**, not from speech, with a source hint such as "(from slide 4)".

**Keep product names and terms exactly as written** (`Parcelry`, `POD`, `DSP`, `geofence`), in the summary sections and in the raw transcript. Fix only a clear transcription error that `reference/people.md` or the terminology files resolve, such as "Parsley" for Parcelry, and only outside the raw transcript.

## Dropped and condensed topics

Topics the owner marked `drop` (side chat, gossip, humor, small talk) appear nowhere in the summary sections. Topics marked `condense` get one line in Topics or Chapters and no Detailed Notes. The Raw Transcript keeps everything, which is what makes dropping safe.

## Output language

Write every summary section in the note language set in CLAUDE.md, whatever language the meeting was held in.

The **Raw Transcript** is the exception. It stays exactly as spoken, in one language or mixed, never translated or normalised.

## Verbosity

Keep every substantive point. Do not pad: no filler, no point repeated in three sections, no narrating the obvious. Detailed Notes are complete on content, and every line earns its place.

## File naming

`YYMMDD-meeting-name-kebab-case.md`: two-digit year, no separators in the date, then the title in kebab case. A meeting on 2026-01-12 titled "Delivery alerts kickoff" becomes `260112-delivery-alerts-kickoff.md`.

One file per meeting. Never add `_summary` or `_transcript` suffixes. The verbatim transcript lives inside the note's `## Raw Transcript` section, never in a second file beside it.

## Split notes (one recording, several notes)

When the owner confirms that one recording holds several sessions, each note follows this format on its own:

- Its own title and frontmatter. `type`, `topics`, `tags` and `participants` describe that session only and may differ between the notes.
- Its own filename, from the session's title.
- Only that session's part of the transcript.
- A line in References that links the others: `Recorded in the same session as [[261103-other-note-name]].`
- Attachments go with the session they belong to.

## Attachments in the note

- Copy each attachment to `attachments/<note-basename>/<original-filename>` next to the note, so the brain stays self-contained.
- Embed images with relative markdown links, so any markdown viewer shows them. Link other files (PDF, slides) instead of embedding them.
- The `## Attachments` section lists every attachment with one line on what it shows.

## Examples

**Good topic headline:** `Proof of delivery photo rules`
**Bad topic headline:** `Discussion about what the photo should show when a driver leaves a parcel`

**Good tag set:** `[feature-sync, ux-design, planning, decisions, priya, tomas]` (one Meeting Type, topic and output tags, names)
**Bad tag set:** `[meeting, work, discussion, stuff]` (none are taxonomy tags)

**Good summary line:** `summary: "Agreed Parcelry asks for a delivery photo; Priya to size geofence alerts; ETA drift threshold left open."`
**Bad summary line:** `summary: "Meeting about deliveries."`

**Good terminology entry:**

| Term | Definition |
|------|------------|
| POD | Proof of delivery: the photo or signature that shows a parcel arrived |

**Bad terminology entry:**

| Term | Definition |
|------|------------|
| POD | A delivery thing |
