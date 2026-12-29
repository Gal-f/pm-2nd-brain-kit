---
name: setup-brain
description: Use when the user sets up this brain or changes its setup - "/setup-brain", "set up my brain", "here are my answers to the questionnaire", "I moved the folder", "I started using Git", "add my task board", "add my notetaker", "add my product development tool". Checks the setup, asks eleven questions and fills the reference files. Safe to run again.
---

# Set up the brain

Talk to the user as "you", in plain words; many users are not technical. Ask in plain chat. Run every command from the brain's root folder, one command per call. "Today" is `date +%Y-%m-%d`.

Limits: never run `git init`, never push, never delete a file. Never guess a fact about the user's work.

## 1. Pick the run

| The user… | Do |
| --- | --- |
| asks to add a task board, notetaker or product development tool | Section 6 only |
| moved the folder or started using Git | Section 2, then the *Save* part of section 5 |
| anything else, and `members/you/preferences.md` does not exist | Sections 2 to 5 |
| anything else, and `members/you/preferences.md` exists | Section 2, then section 7 |

## 2. Setup check

**Detect first, without asking.**

1. Python and the index: run `bash scripts/python.sh scripts/build_index.py`. It works when it prints `INDEX.md written: …`. Then run `python3 scripts/build_index.py`. If that works too, the Python command is `python3`; if not, it is `bash scripts/python.sh`.
2. Operating system and folder path: you know both from your session.
3. Storage: run `ls -a`. Take the first line that fits:
   - `.git` is listed → **Git repository**.
   - The path contains `Mobile Documents` (iCloud Drive), `OneDrive`, `Google Drive`, `GoogleDrive` or `My Drive` (Google Drive), `Dropbox`, or `CloudStorage` (the drive is the folder name after it) → **cloud folder**, with that drive's name.
   - Otherwise → **local folder**.

**Then show the table and ask, in one message.**

| Check | Result |
| --- | --- |
| Python runs | ✅, or ❌ "Install Python 3 from python.org (on Windows, tick *Add to PATH*), then run `/setup-brain` again. The brain works without it; only the index stops refreshing." |
| The index builds | ✅ with the number of files, or ❌ with the error in plain words |
| Storage | the kind you found and the folder's path |
| Git hook (Git repository only) | ✅ on, or "I will switch it on" |

Use 🔧 for anything you fixed. A ❌ does not stop the setup. Ask:
- "Is the storage right?" For a local folder inside Documents or Desktop, add: "If that folder syncs to iCloud, OneDrive or another drive, tell me. Then it is a cloud folder."
- On a first run, also: "How do you want to answer the eleven questions? Fill in `questionnaire.md` (or any file) and tell me its name, paste your answers, or I ask you here in a few rounds."

Then stop and wait. If `.git` sits inside a cloud drive, warn that syncing can corrupt the repository and advise moving the folder out. If the user says Git but there is no `.git`, tell them to make the folder a Git repository themselves and run `/setup-brain` again; until then, use the kind you detected.

**After the user confirms the storage:**

1. In `CLAUDE.md`, compare the line that starts `**Storage:` with the confirmed kind. If they match, change nothing. If not, replace everything from that line up to, but not including, `## Structure` with the matching text from `storage-blocks.md` (next to this file), and keep one empty line before `## Structure`. The paragraph "Written by `/setup-brain`…" and every other line stay as they are.
2. On Git, run `git config core.hooksPath scripts/git-hooks`, then `chmod +x scripts/git-hooks/*`, then `git config --get core.hooksPath` to verify. Run `git status --short` and remember which files were already changed.
3. If `members/you/preferences.md` exists, update its Storage, Operating system and Python lines where they changed.

## 3. The eleven questions

The full questions are in `questionnaire.md`.
- **From a file or pasted text:** any layout works. Match answers to questions by number or by meaning. In `questionnaire.md`, a line that starts with "Example:" is not an answer.
- **In chat:** four rounds, one message each: questions 1, 8; then 2, 3, 7; then 4, 5; then 6, 9, 10, 11. The user may skip any of them.
- **Question 10 blank or skipped** means "no task board". Write nothing for it and do not ask again in this run.
- **Another question blank in a file:** ask about all the blank ones once, in one message. If they stay blank, use the default in section 4.
- **A word with no meaning (question 4)** is a complete answer. Do not ask about it.
- Ask a follow-up only when you cannot place an answer in any file. Put smaller doubts in the proposal as "I assumed…".

## 4. Propose

Send **one message** that lists every file you will write and the main content of each, then your assumptions and defaults, then "Shall I write this?" On Git, say that you will also commit it as "Day zero", with the answers file if it is in this folder. **Write nothing before a yes.** If the user corrects something and says go ahead, apply the correction and write.

Keep each file's header and rules, and add below them. In every reference file you change, set `updated:` to today.

**`reference/people.md`** (questions 1, 2, 3)
- One line per person, in the format the file's rule 3 gives. Leave out `(misheard/aka: …)` when there is none. A "handle with care" note goes at the end of the line. A name in another script gets a Latin spelling as the canonical name and the original as an aka.
- Sections: *My team* holds the user (add "this is you") and the people who build the product with them; *Leadership* is senior management; *External people* are customers, partners and vendors; everyone else goes in *Other teams*.
- *Quick transcription-alias table*: one row per misspelling, product names included.
- *Teams & org units*: `- **Team name** — lead: Name.` If no lead was given, write the contact, or `lead: [?]`.

**`reference/terminology.md` and one file per domain** (questions 1, 4, 5)
- Domain file: `reference/terminology/<domain-in-kebab-case>.md`, built like `reference/terminology/your-first-domain.md`, with its own title and summary. Rename `your-first-domain.md` with `mv` to the first domain's file name, then edit it; create the others. No domains given → propose three to six from the words.
- Entry: `- **Term** (aka …): meaning. [src: setup]`. Leave out `(aka …)` when there is none.
- **A word given with no meaning: `- **Term**: [?] [src: setup]`.** Do not fill it in, even when you think you know it. List these words in the proposal.
- Add the company and each product as terms, with their misspellings as aka. Each term lives in one file only.
- In `terminology.md`, replace the starter line under *Domain files* with one line per domain that names all its terms: `- [Domain](terminology/<file>.md): TERM, TERM, TERM`. Add the slug row `| setup | Your answers to /setup-brain, <today> |`.

**`reference/sources.md`** (questions 6, 10)
- One row per system. Role: `product development tool` for the tool that holds the team's backlog, features and tickets, `notetaker` for the meeting recorder, `task board` for the answer to question 10, empty for the rest. No link → "no link given".
- *Connected to Claude* is `yes` only if the user says so or you see that tool's connector in this session. Otherwise `no`.

**`procedures/meeting-tags-taxonomy.md`** (questions 1, 5)
- *Product* table: one row per product. *Domain Knowledge* table: one row per domain. Tags are lowercase kebab-case in backticks. Do not repeat a tag that is already in the file; for a domain that is the product itself, use `<product>-basics`.

**`CLAUDE.md`** (questions 1, 6, 8, 9): replace every `⟨placeholder⟩` and nothing else.

| Placeholder | Write | Default |
| --- | --- | --- |
| your name, your role, your company | question 1 | ask; these have no default |
| `members/⟨you⟩/` | always `members/you/`, the real folder name | |
| note language, meeting languages | question 8 | English |
| your wiki, product development tool, task tool, chat | the names from questions 6 and 10 | the same words without brackets |
| What must never leave this folder… | question 9, as a full sentence | "Raw transcripts never leave this folder." |

If question 9 contradicts the sentence after it ("Summaries may be shared…"), correct that sentence too.

**`reference/open-threads.md`** (question 11): under *Open*, one `### <the question, in the user's words>` per question, each followed by three lines: `- **Status:** open, no answer yet`, `- **Source:** setup questions`, `- **Last seen:** <today>`.

**`members/you/preferences.md`** (new; questions 1, 7):

```markdown
---
title: "Your Preferences"
type: "reference"
updated: "<today>"
tags: []
summary: "Settings the skills read: name, operating system, Python command, storage, recurring meetings and how you write."
---

# Your Preferences

- **Name:** <full name>
- **Operating system:** <macOS, Windows or Linux>
- **Python command:** `<python3 or bash scripts/python.sh>`, or "none found"
- **Storage:** <local folder, cloud folder (drive name) or Git repository>
- **Set up on:** <today>

## Recurring meetings

| Meeting | How often | Who | File name ending |
| --- | --- | --- | --- |

## How I write

<!-- Empty for now. Add your spec structure, your user-story format and your tone, or ask Claude to interview you. -->
```

*File name ending* is the meeting's name in kebab-case, for example `weekly-sync`.

## 5. Write, check, save

1. After the yes, write all the files in one go. Then search `CLAUDE.md` for `⟨` and fix every hit until there is none.
2. Run `bash scripts/python.sh scripts/build_index.py`. It should end with `0 lint warning(s)`. If not, read the Lint section of `INDEX.md` and fix what you wrote. Skip this step if Python is missing.
3. **Save.** Local or cloud folder: nothing to do; run no Git command. Git: run `git add -A`, then `git commit -m "Day zero"`. If `git log --format=%s` already shows "Day zero", use the message "Update setup". If the repository already had commits and files unrelated to the setup were changed before you started, add only the setup's files by name and tell the user what you left out. If the commit fails because Git has no name or email, ask the user to set them, then commit.
4. Finish with one message. It has these parts, in this order.

   **First, what was done**, with no heading of its own: the check table as it ended; the files written; the defaults used and the words marked `[?]`.

   On a later run (section 7), stop there. On a first run, add the three parts below, each under its heading as written here. Copy their lines and fill in only what is in `<angle brackets>`.

   **Try now**
   - `/capture` and the thing on your mind right now.
   - `/process-meeting` with a meeting transcript: put the file in `meeting-summaries/raw-transcripts-to-clean/` and tell me its name, or paste the text.
   - `/prep-meeting <first name of a person in their people file>`, once that first meeting note exists.

   **In the next few days**
   - Run `/process-meeting` after each meeting. The brain feels thin until it holds about ten meetings. Every note adds people, terms and open questions.
   - Start the day with `/start-day` and close it with `/end-day`.
   - Ask in plain words: "What did we decide about <a product or topic from their answers>, and why?" The answer names the notes it came from, or says that nothing is here on it yet.
   - When a few captures wait in the inbox, run `/process-inbox`.
   - Once a week, run `/weekly-review`. Put the same slot in your calendar now.
   - Tell me your top three for this week, and `/start-day` builds the morning brief around them.
   - In a month, ask me the three questions you gave in question 11. That is your test of whether the brain works. (Leave this line out if question 11 was skipped.)

   **Read on**
   - The guide, from "Your first three wins": https://gals-pm-2nd-brain-kit.vercel.app/?utm_source=kit_setup_brain&utm_medium=skill#wins
   - Or `README.md` in this folder, from "Step 4: Check the index".
   - Later, say "add my task board", "add my notetaker" or "add my product development tool". The other next steps are in the README, under "Next steps".

## 6. Add one tool

This changes `reference/sources.md` and no other file. Skip the setup check and the other questions.

1. You need the tool's name, its link, and whether it is connected to Claude. Ask only for what the user has not said, in one message. If they said it all, write the row now; their request is the yes.
2. Find the row whose *Role* is the one being added (`task board`, `notetaker` or `product development tool`).
   - No such row → add a new one, even if a row with another role has the same link. Leave that other row alone.
   - The same tool → update that row.
   - A different tool → ask whether it replaces the old one.
3. Set `updated:` to today. On Git, commit `reference/sources.md` and `INDEX.md` with the message "Add <tool>".
4. If it is not connected, say how: add the tool's connector in Claude's settings, sign in, then tell me it is connected. Do not try to connect it yourself.

## 7. A later run

1. Look for what is missing: a `⟨` in `CLAUDE.md`, or no entries in `people.md`, the terminology files, `sources.md`, the *Product* and *Domain Knowledge* tables, or `open-threads.md` (an entry under *Resolved* counts).
2. Nothing missing and no new answers → say that all is in place and that "add my task board" (or notetaker, or product development tool) adds a tool. Stop. A missing task board is not a gap; do not ask about it.
3. Something missing → ask only the questions that fill it. New answers → use those. Then follow sections 4 and 5 for those files only.
4. Add to what is there. Never remove or rewrite an entry. If a new answer contradicts one, show both and ask.
