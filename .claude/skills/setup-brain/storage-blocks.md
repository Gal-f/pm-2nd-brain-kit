# The three texts for "How this brain is stored"

`/setup-brain` copies one of these into `CLAUDE.md`. Copy the lines between the fences exactly. In the cloud text, replace both `⟨drive name⟩` with the drive's name.

## Local folder

```markdown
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
```

## Cloud folder

```markdown
**Storage: cloud folder (⟨drive name⟩), no Git.**

- **Save:** a file you wrote is saved; the drive syncs it. There is nothing to commit. Never run a
  git command in this folder, and never run `git init`: a synced drive can corrupt a Git repository.
- **Archive a superseded file:** move it to `archive/`. Never delete it.
- **Retire a processed raw transcript:** once its text is verified inside the note, move it to
  `archive/raw-transcripts/` (create the folder first).
- **What changed since a date:** use the files' modified dates
  (`find . -name '*.md' -newermt <YYYY-MM-DD>`), leaving out `INDEX.md`, `archive/` and `.claude/`.
- **Read:** a file the drive keeps online-only downloads when it is read. If a read fails, the
  computer is probably offline: say so, and do not treat the file as missing or empty.
- **Weekly review storage checks:** look for conflict copies, files the drive named like
  `<name> (1).md`, `<name>-<computer name>.md` or `<name> (conflicted copy).md`. They mean two
  computers edited at once. Show both versions to the owner; never pick one yourself.
- **Undo:** ⟨drive name⟩ keeps earlier versions of a file for a limited time, and the owner
  restores them in the drive's own app. Say so when they ask to undo something. The rule "never
  delete or overwrite without confirmation" still comes first.
```

## Git repository

```markdown
**Storage: Git repository.**

- **Save:** when a piece of work is complete, `git add` the files you changed and commit them with
  a short descriptive message. `/capture` commits at once. Keep any remote private.
- **Archive a superseded file:** `git mv` it to `archive/`, creating the target folder first. For a
  file Git does not track yet, use plain `mv`. Never delete it.
- **Retire a processed raw transcript:** once its text is verified inside the note, `git rm` it;
  Git history keeps it. If Git has not committed the file yet (it was pasted or just dropped in),
  commit it first, then `git rm` it.
- **What changed since a date:** `git log --since='<YYYY-MM-DD> 00:00' --name-only --format= -- '*.md'`,
  leaving out `INDEX.md`, `archive/` and `.claude/`.
- **Weekly review storage checks:** uncommitted changes (`git status --short`), and
  `git config --get core.hooksPath` returns `scripts/git-hooks` (`/setup-brain` sets it).
- **Undo:** Git history keeps every committed version.
```
