---
name: process-meeting
description: Turn a written meeting transcript (pasted text, or a .txt, .md, .vtt or .srt file), with or without screenshots or slides, into a structured meeting note with the verbatim transcript embedded at the bottom. Use whenever the user asks to summarize, process or structure a meeting or a transcript, or to create meeting notes, even if they do not name this skill.
---

# Process a meeting

One meeting becomes one note: summary, decisions, actions, open questions, detailed notes, and the verbatim transcript at the bottom. Completeness and accurate frontmatter matter more than brevity.

This skill takes written text only. For a recording, ask the user to transcribe it with any tool and bring back the text.

## Two rules for the transcript

1. **Never re-type it into the note.** A shell command copies it there. Re-typing wastes tokens and can silently change the record.
2. **Never translate, correct or normalise it.** It stays as spoken, in any language, timestamps intact. Correct names and terms only in the summary part of the note.

## 1. Read first

- `procedures/meeting-summary-output-format.md`: the note template. Follow it exactly.
- `procedures/meeting-tags-taxonomy.md`: the only allowed tags. If a needed tag is missing, use the closest one and say so.
- `reference/people.md` and `reference/terminology.md`, then the files under `reference/terminology/` that match the meeting's topics. They resolve garbled names, and what they already hold needs no explaining or asking.
- `members/you/preferences.md`, if it exists: its *Recurring meetings* table. When this meeting is one of them, propose `YYMMDD-<file name ending>.md` as the filename.
- The whole transcript (a long one in parts) and every attachment.

## 2. Get the transcript into a file

- **Given a file:** use it where it is.
- **Pasted in chat:** first save it as `meeting-summaries/raw-transcripts-to-clean/YYMMDD-topic-slug.md`. Put `type: transcript` and `status: unprocessed` in frontmatter, then the pasted text exactly as pasted. This is the one time the text passes through you, so add, drop and fix nothing.

## 3. One checkpoint

Before you write the note, ask **once**, all items together. Use a choice dialog if the session has one. If not, ask in plain chat and wait for the answer. Never turn it into a series of questions.

| Ask about | When |
| --- | --- |
| **Where it goes:** proposed title, folder, filename and tags | Always |
| **Topics:** each one marked `keep` (full detail), `condense` (one line) or `drop`. Propose `drop` for small talk, gossip and jokes | Always |
| **Speakers:** map unclear labels ("Speaker 1") to names. When most are unclear, list them in the order they first speak, each with a timestamp and your best guess | A speaker is unclear |
| **Names and terms** you cannot resolve from the reference files, the context or the attachments | At least one exists |
| **Split:** proposed titles and boundaries | The file holds two or more unrelated meetings |
| **Anything else you would have to guess:** the date, an action item's owner, whether two spellings are one person | It affects accuracy |

Give each name, term or speaker you ask about its timestamp. If there are no timestamps, give the line number and a few words of the line.

If the user says to go ahead or skips an item, use your proposal. Do the same for everything if the request says nobody is there to answer. In both cases, list the defaults you used in a short `## Assumptions` section of the note, just before `## Detailed Notes`. A term still unknown is marked `[?]`.

## 4. Write the note

- Folder: `meeting-summaries/customer-interviews/` for an interview or working session with a customer, otherwise `meeting-summaries/team-meetings/`. Filename: `YYMMDD-topic-slug.md`. Never overwrite an existing note.
- Write everything from the frontmatter down to the `## Raw Transcript` heading, and **stop there**.
- Dropped topics are left out of the summary part. The transcript still holds them.
- Attachments: copy each to `attachments/<note-basename>/` next to the note and list it under `## Attachments`. Use them to fix spellings and add figures, marked like "(from slide 4)".

Then append the transcript with the shell. `<raw>` is the transcript file, `<note>` is the note.

**The file has no frontmatter:**

```bash
printf '\n' >> "<note>"
cat "<raw>" >> "<note>"
```

**The file starts with a `---` frontmatter block:** leave that block out, so the note has only its own. Find the line number of the closing `---`, and let `<start>` be the line after it:

```bash
printf '\n' >> "<note>"
tail -n +<start> "<raw>" >> "<note>"
```

**Split:** append each note's own line range, for example `sed -n '1,214p' "<raw>" >> "<note-1>"` and `sed -n '215,$p' "<raw>" >> "<note-2>"`. The ranges must cover the whole transcript with no gap or overlap. Each note gets its own frontmatter, and a line in References linking the others.

## 5. After the note

Do these in order, in the same turn. The note alone is not done.

1. **Verify.** Compare the end of the note with the source, byte for byte. Count the source's bytes, then use that number as `<bytes>`:

   ```bash
   wc -c < "<raw>"
   tail -c <bytes> "<note>" | cmp - "<raw>"
   ```

   No output means they are identical. If you left out frontmatter or split the file, put the same `tail -n +<start> "<raw>"` or `sed -n` command in place of `"<raw>"`: pipe it to `wc -c`, then compare with `cmp <(that command) <(tail -c <bytes> "<note>")`. On any difference, stop before step 2: write this new note again up to its `## Raw Transcript` heading, append again and verify again.
2. **Retire the source**, only after step 1 passes: follow **Retire a processed raw transcript** under "How this brain is stored" in CLAUDE.md. This applies to files in `meeting-summaries/raw-transcripts-to-clean/`. Leave a file from anywhere else where it is.
3. **Update the reference files, after a yes.** Show the proposed changes together, then write what the user approves:
   - `reference/people.md`: new people, new role information, misheard spellings. An identity you could not confirm goes under **Unresolved identities**.
   - `reference/terminology/`: new terms and aliases, with the note's basename as the source slug. Add the slug to the legend in `reference/terminology.md`.
   - `reference/open-threads.md`: questions, disputes or blockers left with no owner.

   Follow each file's header rules. If nothing is new, ask nothing. If nobody can answer, write nothing and list the proposals in your report.
4. After completing the primary task, run the checkpoint in `procedures/knowledge-enrichment.md`. Do not offer again an open thread you handled in step 3. If nobody can answer, list the candidates and write nothing.
5. **Refresh and save.** Run `bash scripts/python.sh scripts/build_index.py`, then follow **Save** under "How this brain is stored".

End with a short report: the note's path, that the transcript was verified, what else changed, and anything still marked `[?]`.
