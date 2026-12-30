# Gal's PM Second Brain Kit

**Build your own second brain: the starter kit for product managers.**

> [!TIP]
> **Prefer a step-by-step guide?** [Open the kit's guide](https://gals-pm-2nd-brain-kit.vercel.app/?utm_source=kit_readme&utm_medium=github). It is the same setup, one step at a time, and it ticks off your progress. You can also reach Gal there.

Your second brain is a context layer that lives alongside you. It holds your meetings, your decisions, your people and your product's language, and it feeds them to every AI agent you use, so each one works as if it had been in the room. Nothing you said gets lost, and every answer cites its source. Underneath, it is plain text files on your own computer.

This kit is a clean copy that gets tailored to you as you use it. You download it, open it in [Claude Code](https://code.claude.com/docs/en/overview), and answer eleven questions. After one evening it knows *your* company, people and jargon.

**Start:** [Set it up in one evening](#-one-evening-to-set-up) · [What you can do with it](#-what-you-can-do-with-it) · [Is it for me?](#-simple-on-purpose)

**Understand:** [What this is](#-what-this-is) · [What's in the box](#-whats-in-the-box) · [Principles](#-principles) · [How it works](#-how-it-works-four-steps-and-a-weekly-check-up) · [The eleven questions](#-the-questionnaire)

**Go further:** [Next steps](#-next-steps-add-things-when-you-are-ready) · [Sharing it later](#-later-from-a-personal-brain-to-a-shared-one) · [Where this comes from](#-where-this-comes-from)

**Fine print:** [Not in the kit](#whats-deliberately-not-in-the-kit) · [Privacy and cost](#-privacy-cost-and-the-honest-part) · [Not tested yet](#-not-tested-yet) · [License](#license-and-credits)

## ✨ What you can do with it

| You want to… | Do this | You get |
| --- | --- | --- |
| Save a thought without stopping work | `/capture` and the thought | A file in your inbox, in five seconds |
| Remember what a meeting decided, and turn what was said into actions | `/process-meeting` and the transcript | A note with the summary, decisions and action items, and the full transcript at the bottom. Then it offers the follow-ups: an update to your knowledge files, an open question to track, ready-to-paste task text |
| Walk into a meeting prepared | `/prep-meeting` and a name or topic | A one-page brief: where things stand and what is still open, with sources |
| Find out what was decided, or who owns something | Ask in plain words: "What did we decide about pricing, and why?" | An answer that names the notes it came from, or an honest "nothing here on that" |
| Start and end your day | `/start-day`, `/end-day` | A morning brief; a shutdown that sets tomorrow's priorities |
| Put saved thoughts where they belong | `/process-inbox` | A proposed place for each item, filed after your approval |
| Keep the brain healthy | `/weekly-review`, once a week | A short list of what is late, stale or missing, with proposed fixes |

You type the `/` skills in Claude Code. There are eight: the seven in this list, plus `/setup-brain`, which you run on the first evening.

## 🧠 What this is

It is a personal brain, for a product manager's work. It is yours alone, on your computer. It holds your meetings, the people you work with, your product's vocabulary, and the questions nobody has answered yet.

Gal built the original as his own second brain, to change how he works as a product manager. It later turned into his product team's shared brain. This kit is the personal one. What sharing takes is in ["Later: from a personal brain to a shared one"](#-later-from-a-personal-brain-to-a-shared-one).

In the kit you get the folders, the rules, eight skills, a script that builds the index, and the eleven-question questionnaire.

## 🌱 Simple on purpose

This kit is built simple by design.

- **You are starting your first second brain?** It is simple so that more people can start. You can add more later, when you want it: your task board, your notetaker, your product development tool. See ["Next steps"](#-next-steps-add-things-when-you-are-ready).
- **You already built one, or you are an advanced user?** Scan the kit, take the parts you like, and change them to fit your own system.

Some parts were left out so that you can start without much setup. The biggest one is sharing. The full list, with reasons, is in ["What's deliberately not in the kit"](#whats-deliberately-not-in-the-kit).

## 📦 What's in the box

```
your-second-brain/
├── README.md                     ← this file
├── CLAUDE.md                     ← the rules your assistant works by (/setup-brain fills in the blanks)
├── INDEX.md                      ← automatic map of everything, one line per file; the brain reads this first
├── questionnaire.md              ← the eleven questions (/setup-brain asks the same ones)
├── inbox/                        ← drop zone: anything, five seconds, no format
├── meeting-summaries/            ← one file per meeting, transcript at the bottom
│   ├── raw-transcripts-to-clean/ ← transcripts waiting to be processed
│   ├── team-meetings/
│   └── customer-interviews/
├── knowledge/                    ← what the brain learns over time
│   ├── insights/                 ← conclusions that come from several meetings
│   ├── product/
│   ├── domain/
│   ├── strategy/
│   └── competition/
├── reference/                    ← lists the brain updates after every meeting, with your approval
│   ├── people.md                 ← who's who, and how your transcription tool misspells them
│   ├── terminology.md            ← glossary index; the terms are in terminology/, one file per domain
│   ├── open-threads.md           ← open questions that nobody owns yet
│   └── sources.md                ← which of your other tools holds what (links, never copies)
├── procedures/                   ← how the brain works: tags, note format, follow-ups, maintenance
├── members/you/                  ← your priorities, and your preferences after setup
├── archive/                      ← old versions move here instead of being deleted
├── scripts/                      ← helper scripts the brain runs for you; they need Python, nothing else to install
├── .claude/                      ← hidden folder: the eight skills, and the settings that keep the index fresh
├── .gitignore, .gitattributes    ← used only if you use Git
└── LICENSE
```

## 🧭 Principles

- Five-second capture.
- Never say twice.
- The brain asks; it never guesses.
- Turn spoken words into actions.
- Knowledge is indexed to be easily retrievable.
- Every answer cites its source.
- Automate the mechanical, gate the judgment.
- Maintain it or it rots.

## 🔄 How it works: four steps and a weekly check-up

1. **Capture.** Get it out of your head in five seconds, into `inbox/`. A meeting enters as its transcript.
2. **Clarify.** The brain asks you once, at the right moment: which topics to keep, who "Speaker 2" was, what that unknown acronym means. What it cannot resolve is marked `[?]`. It does not guess.
3. **Enrich.** One meeting note feeds many places: the people file, the glossary, the open questions, the knowledge folders. You approve each change. The index rebuilds itself every time Claude saves a file.
4. **Act.** The brain turns words into work: a one-page brief before a meeting, ready-to-paste task or ticket text after it. You approve before anything leaves.

**Once a week: check for rot.** `/weekly-review` looks for items that waited too long, old open questions and missing details. If you ask, it also looks for new notes that contradict older ones.

## 🚀 One evening to set up

One to two hours, and you can do it in parts. It will feel thin for a few days, until it holds ten or so meetings. Then you'll start feeling how powerful it gets.

| Step | What you do |
| --- | --- |
| Before you start | [Check that you have two things installed](#before-you-start) |
| 1 | [Get the kit, privately](#step-1-get-the-kit-privately) |
| 2 | [Open the folder in Claude Code](#step-2-open-the-folder-in-claude-code) |
| 3 | [Run `/setup-brain`](#step-3-run-setup-brain) |
| 4 | [Check the index](#step-4-check-the-index) |
| 5 | [Make your first capture](#step-5-make-your-first-capture) |
| 6 | [Process your first meeting](#step-6-process-your-first-meeting) |
| 7 | [Get your first brief](#step-7-get-your-first-brief) |
| 8 | [Book the weekly review](#step-8-book-the-weekly-review) |

### Before you start

This takes about fifteen minutes. You need two things:

| You need | Check it: open a terminal and type | If it is missing |
| --- | --- | --- |
| **Claude Code**, with a Claude subscription or API billing | `claude --version` | Follow the [install guide](https://code.claude.com/docs/en/overview) |
| **Python 3** | `python3 --version` | On a new Mac, this command offers to install Apple's command line tools. Say yes. |

- **You do not need Git.** The kit works in a plain folder. If you already use Git, it works there too and gives you a bit more: see ["What Git adds"](#what-git-adds).
- **Other AI assistants** that can read a folder and follow a `SKILL.md` file should work with small edits, but this is not tested.

### Step 1: Get the kit, privately

> [!IMPORTANT]
> Your copy will hold names and meeting transcripts. **Keep it private, always.** Never put it in a public repository or a shared folder.

Pick one path:

| Path | For you if… | Where the brain lives |
| --- | --- | --- |
| **A. With Git** | you already use Git | a private Git repository on your computer |
| **B. Local folder** | you don't use Git | a normal folder on your computer |
| **C. Cloud folder** | you don't use Git and want the folder in OneDrive, Google Drive or similar | a synced folder on your computer |

Not sure? Take path B.

**Path A: with Git.** On [the kit's GitHub page](https://github.com/Gal-f/pm-2nd-brain-kit), choose *Use this template*, create a **private** repository, and clone it. That private copy is stored on GitHub, and so is everything you push to it, your transcripts included; if you want the brain on your computer only, clone the kit and never push. Don't fork the kit: a fork of a public repository is public too. Or clone the kit directly:

```bash
git clone https://github.com/Gal-f/pm-2nd-brain-kit.git my-brain
```

**Path B: local folder.** [Download the kit as a zip](https://github.com/Gal-f/pm-2nd-brain-kit/archive/refs/heads/main.zip) and unzip it. Rename the folder, for example to `my-brain`, and move it where you want it, for example into your home folder. That is all. If your Documents or Desktop folder syncs to iCloud or OneDrive, a folder inside it is path C.

**Path C: cloud folder.** Do path B, and put the folder inside your synced drive. Read these notes first:

<details>
<summary><b>☁️ Five things to know before you use a cloud folder</b></summary>

<br>

- **The folder must exist on your computer, and stay there.** You need the drive's desktop app (OneDrive, or Google Drive for desktop). Set this folder to stay on the device: "Always keep on this device" in OneDrive, "Available offline" in Google Drive. A file that the drive made online-only opens only while you are online. A folder you only see in the browser does not work.
- **Open it through the drive.** In the Claude desktop app, in Finder (Mac) or in File Explorer (Windows), reach the folder through the drive's entry in the sidebar. A Mac may ask once to let Claude or your terminal read the drive's files. Allow it.
- **Your transcripts will sit in that cloud.** Check that your company allows it before your first meeting. A personal drive is usually the wrong place for work transcripts.
- **No Git there.** Pick path A or path C, not both.
- **One computer at a time.** If two computers edit the folder at once, the drive makes conflict copies. A cloud folder is not a way to share the brain with a team.

Drives other than OneDrive are not tested. They may work the same way.

</details>

> [!WARNING]
> **Never keep a Git repository inside a synced folder** (iCloud, Dropbox, Google Drive, OneDrive). Sync tools can corrupt it.

### Step 2: Open the folder in Claude Code

In the Claude Code desktop app, choose the folder. In a terminal, go to the folder and run `claude`.

Claude Code asks once whether you trust this folder. Say yes. The small automatic jobs that keep the index fresh run only in a folder you trust.

Claude Code also asks before it writes or moves a file. Once you trust it, you can answer "don't ask again", or switch on its auto mode.

### Step 3: Run `/setup-brain`

Type `/setup-brain`. It does two things:

1. **It checks the setup.** It confirms that Python runs and the index builds. It detects which path you are on and asks you to confirm. It writes the answer into `CLAUDE.md`, and every skill follows it from then on. On path A it also switches on the kit's Git hook for you.
2. **It asks [the eleven questions](#-the-questionnaire) to get to know you**, in a few short rounds, or reads them from a file you filled in. Then it proposes your first files: people, glossary, tools, tags and rules. Review the proposal, correct it, confirm. None of these files is written before you approve.

🎉 **You just got yourself a second brain!**

You can do the questions in parts: skip what you don't have yet, and run `/setup-brain` again later. It asks for what is still empty. A skipped language or privacy question gets a default, which the closing message names; tell Claude if you want it changed. Run `/setup-brain` again too if you move the folder or start using Git.

### Step 4: Check the index

Open `INDEX.md`. The files you just made should be there, each with a one-line summary.

You never build the index by hand. It refreshes when a session starts and every time Claude saves a file. On path A, `/setup-brain` also makes your first commit, "Day zero".

### Step 5: Make your first capture

Type `/capture` and the thing you are thinking about right now. A file appears in `inbox/` straight away. (On path A it is committed too.) You don't need to decide where it belongs or what to do with it. That comes later, when you have time to process the thought.

### Step 6: Process your first meeting

> [!IMPORTANT]
> **Check your company's policy before your first transcript.** Your company may restrict recording meetings, or sending transcripts to an AI vendor. See [Privacy](#-privacy-cost-and-the-honest-part).

1. **Get a transcript** from whatever you record with: Teams, Zoom, Google Meet or a notetaker ([no notetaker yet?](#no-notetaker-yet)). A `.txt`, `.md`, `.vtt` or `.srt` file works, and so does pasted text.
2. **Run `/process-meeting`.** Put the transcript file in `meeting-summaries/raw-transcripts-to-clean/` and tell it the file's name, or paste the text. A file is better: it is copied into the note untouched, while pasted text passes through the assistant once. Start the file's name with the date, as year, month, day: `261225-roadmap-sync.md` is 25 December 2026. Files named this way sort by date.
3. **Answer its questions.** The questions about the meeting come once, all together. After the note is written, it asks before it updates your people and glossary files.
4. **Read the note:** summary, decisions, action items, the terms that came up, and the word-for-word transcript at the bottom.
5. **Look at `reference/people.md`.** Once you approve the update, the new people from the meeting are in it.

#### No notetaker yet?

A few to start with, Gal's personal recommendations: [Granola](https://go.granola.ai/gal-lacks-froind), [Wispr Flow](https://wisprflow.ai/r?GAL225) and [Spinach](https://www.spinach.ai/?utm_source=gal_lacks_froind&utm_medium=affiliate&utm_campaign=pm_2nd_brain_kit). Each has a free plan, handles Hebrew, English and a mix of the two, names the speakers, and lets you copy the whole transcript. Some of these links are affiliate links, and Gal may earn a small commission.

Or use what you already have: the built-in transcripts in [Zoom](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0064927), [Google Meet](https://support.google.com/meet/answer/12849897?hl=en) or [Microsoft Teams](https://support.microsoft.com/en-us/teams/meetings/start-stop-and-download-live-transcripts-in-microsoft-teams-meetings), on paid or work plans.

### Step 7: Get your first brief

Type `/prep-meeting` and a name from your people file. The brief cites the note you just made. This is the moment the brain starts paying back.

### Step 8: Book the weekly review

Put thirty to sixty minutes in your calendar, the same slot every week, and run `/weekly-review`. It reports what is late or stale and proposes fixes. It changes none of your notes without your approval.

Two daily skills are there from the first day. `/start-day` gives you a morning brief. `/end-day` is a short shutdown that makes sure nothing is left in your head overnight. Both get better once you keep a priorities file and tell the brain where your task board is (question 10).

### If something fails

| What you see | What to do |
| --- | --- |
| Claude Code does not answer | Check that you are signed in |
| Typing `/setup-brain` does nothing | First check that you opened the kit's own folder, the one that holds `CLAUDE.md`, and not the folder above it. If the hidden `.claude` folder is missing (in Finder, Cmd+Shift+. shows hidden folders), download the kit again and copy its `.claude` folder into yours |
| The index does not refresh | Python is missing. The rest of the brain still works; install Python to get the index back |
| Anything else | Run `/setup-brain` again. It checks the setup and tells you what is missing |

### What Git adds

The brain works the same on all three paths. Without Git you give up three things:

| Without Git, you lose | What covers part of it |
| --- | --- |
| **Undo.** If a file is overwritten, the old version is gone. | Your drive's version history (path C) or your computer's backup. The brain also never overwrites or deletes a knowledge file without asking you, and it moves old files to `archive/`. |
| **An exact list of what changed** since last week. | The weekly review uses the files' modified dates. |
| **Sharing the brain with a team.** | Nothing. A shared brain needs Git, and more than Git: see ["Later"](#-later-from-a-personal-brain-to-a-shared-one). |

You can start with a folder and move to Git later. Make the folder a Git repository (outside any synced drive) and run `/setup-brain` again.

## 📝 The questionnaire

Eleven questions. Your answers become your first files. Run `/setup-brain` and answer in chat, or fill in [`questionnaire.md`](questionnaire.md) first and tell `/setup-brain` that your answers are there. Short answers are fine, and you can skip a question.

> [!TIP]
> Want to save time on the evening? Read the questions first. Numbers 2 (the ten people) and 4 (the twenty words) take the longest.

<details>
<summary><b>See the eleven questions, and what each one creates</b></summary>

<br>

| # | Question | What it creates |
| --- | --- | --- |
| 1 | Your name, your company, your role, and the product or products you own, one line each. | The "What this folder is" part of `CLAUDE.md`; the Product tags; your first glossary entries |
| 2 | The ten people you meet most: name, role, team, and how your transcription tool misspells each name, if you know. Add a private "handle with care" note where one would help you. | `reference/people.md`, with the misspellings |
| 3 | The groups and teams you work with (engineering groups, design, customer success, sales), each with its lead. | The teams section of `reference/people.md` |
| 4 | Twenty words a new hire would not understand on day one: acronyms, internal tool names, domain jargon. Add a one-line meaning where you have one. Leave the rest blank and the brain marks them `[?]`. | `reference/terminology.md` and its first domain files |
| 5 | Which three to six domains do those words fall into? (For example: your product, your industry, your tooling, go-to-market.) | One file per domain in `reference/terminology/`; the Domain tags |
| 6 | Which systems hold knowledge the brain must point at but never copy: wiki, product development tool, chat, shared drive, meeting recorder. For each: what lives there and a link. | `reference/sources.md`; the "never duplicate" rule in `CLAUDE.md`, with your tools' names |
| 7 | Your recurring meetings: name, cadence, who attends. | The recurring meetings table in `members/you/preferences.md`, with a file name for each meeting's notes |
| 8 | The languages your meetings happen in, and the language your notes should be written in. | The language rule in `CLAUDE.md` |
| 9 | What must never leave this folder (raw transcripts, customer names, salaries, performance conversations) and what is shareable (summaries). | The privacy rule in `CLAUDE.md` |
| 10 | Optional: your personal task board (Trello, Monday or another tool), its link, and whether that tool is connected to Claude. | A task-board row in `reference/sources.md`, which `/start-day` and `/end-day` read |
| 11 | The three questions you wish you could answer today without asking anyone. | Your first entries in `reference/open-threads.md`, and your test in a month: ask the brain |

</details>

## 🪜 Next steps: add things when you are ready

The setup above gives you a working brain. Nothing below is needed on the first evening. Add each one when you feel the need for it, in any order.

| Next step | Worth doing when… | How | What you get |
| --- | --- | --- | --- |
| **Keep a priorities file** | you want `/start-day` to be more than a list of what is waiting | Tell Claude your top three for the week, or edit `members/you/priorities.md` | A morning brief built around what matters to you this week |
| **Connect your task board** (Trello, Monday or another tool) | you keep your personal tasks in a tool | In Claude, add that tool's connector and sign in. Then say "add my task board" | `/start-day` lists your open tasks; `/end-day` updates them, after your approval |
| **Connect your notetaker** | you are tired of exporting and pasting transcripts | If your notetaker has a connector for Claude, add it and sign in. Say "add my notetaker". Then ask Claude to bring your last meeting's transcript into `raw-transcripts-to-clean/` and run `/process-meeting` | Meetings go in without the export step |
| **Write down how you write** | you ask the brain for specs, user stories or ticket text | Fill the "How I write" section of `members/you/preferences.md`: your spec structure, your user-story format, your tone. Or ask Claude to interview you and write it | Every draft follows your way, without you repeating it |
| **Connect your product development tool** (Jira, Monday.dev or another) | you want features and epics read from, and written to, that tool | Add the tool's connector in Claude and sign in. Then say "add my product development tool" | Claude reads your tickets live when you ask, and writes one through the connector after you approve the draft |
| **Move to Git** | you want undo and history | See ["What Git adds"](#what-git-adds) | Every version of every file |
| **Share the brain with your team** | the personal brain works and others want in | See ["Later"](#-later-from-a-personal-brain-to-a-shared-one) | A second project; talk to Gal first |

Two things to know:

- **Connectors are set up in Claude, not in this kit.** Whether a tool has one, and whether you may use it at work, depends on the tool and on your company.
- **Tell the brain what you connected.** It looks in `reference/sources.md` to learn which tools you use and what each one holds.

## 📚 Where this comes from

*Gigantum humeris insidentes*: standing on the shoulders of giants. Many of the kit's principles are Gal's own. These concepts and the people behind them inspired the brain and made it much better:

| Source | What the kit adopted from it |
| --- | --- |
| Andrej Karpathy, [llm-wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) | Markdown files, an index read first, raw sources never changed; the model files and the human approves |
| David Allen, [Getting Things Done](https://gettingthingsdone.com/what-is-gtd/) | Capture, then clarify, then a weekly review |
| Tiago Forte, [Building a Second Brain](https://fortelabs.com/blog/basboverview/) | Capture, Organize, Distill, Express, with an AI assistant doing the organizing and distilling |
| Cal Newport, [shutdown ritual](https://calnewport.com/drastically-reduce-stress-with-a-work-shutdown-ritual/) | The steps of `/end-day` |
| Nufar Gaspar, [Company Brain Operator's Guide](https://nufargaspar.com/writing/company-brain-operators-guide) | Promote the knowledge, never the container. This is why the kit is a folder and not a product |

**Further reading, including the counter-arguments:**

- [An LLM wiki won't compound your knowledge](https://bitsofchris.com/p/an-llm-wiki-wont-compound-your-knowledge) argues that only thinking in your own words compounds. The kit's answer: your captures stay word for word, and nothing becomes knowledge without your judgment. Read it before you decide.
- [Karpathy's llm-wiki versus Zettelkasten](https://yu-wenhao.com/en/blog/karpathy-zettelkasten-comparison/) explains why a model that keeps rewriting its own pages smooths the detail out of them. This is why knowledge files here grow by adding and replacing sections, never by rewriting the whole file.

## What's deliberately not in the kit

| Left out | Why, and what to do instead |
| --- | --- |
| **Integrations with specific tools** (product development tools, wikis, task boards) | They depend on your company's setup. The rule ships: point at other tools, never copy them, and write to them only after your approval. The daily skills use your task board only if you connected it to Claude yourself. If not, `/end-day` gives you text to paste. |
| **Fetching transcripts** | The kit takes any transcript you can export or paste. How you record is your choice. |
| **Turning audio into text** | What you may use depends on your company's policy. Transcribe with any tool and give the text to `/process-meeting`. |
| **Content** | No meetings, people, terms or insights from the original brain. The kit starts clean by design. |
| **Project folders, team repositories and sharing** | The original grew them in its later months. This kit is personal only. Its folders and conventions are the ones the shared version grew from, so most of what you build now carries over. |

## 👥 Later: from a personal brain to a shared one

This kit gives you a personal brain. Sharing is out of scope for it, on purpose: get one brain working for one person first.

Turning it into a brain your team shares is a second project, not a setting, and it is out of scope for this kit. For direction only, this is how Gal's PMOS, the shared brain his team uses, does it today:

| What sharing involves | How Gal's PMOS does it |
| --- | --- |
| One place for the team | One shared Git repository. A brain in a local or cloud folder moves into a Git repository first. |
| A private layer for each person | Raw transcripts, the word-for-word transcript behind each summary, private notes and the inbox stay in a layer only their owner sees. It is never pushed to the shared repository. |
| Deciding what is shared | The meeting summary is shared. The transcript stays with its author. A sensitive meeting, such as a 1:1, can stay private as a whole. |
| Changing shared content | Through pull requests: a proposed change that someone reviews before it lands. Nobody writes to the shared brain directly. |

Each row is its own piece of work to build and test, which is why none of it is in a first version.

When you get there, feel free to reach out to Gal to learn more. It is not a trivial shift. The links are under ["License and credits"](#license-and-credits).

## 🔒 Privacy, cost and the honest part

- **Private by default.** Never put a transcript anywhere but this folder. Share summaries, not raw text. With Git (path A), keep the repository private, or on your computer only. In a cloud folder (path C), your transcripts are stored in that cloud too, so use a drive your company allows for them.
- **Your transcripts go to Anthropic.** The kit runs on Claude Code, so Anthropic processes them under your plan's terms. Check that this is allowed where you work before the first meeting.
- **It costs money to run.** The kit is free. Claude Code needs a subscription or API billing.
- **This is an ongoing project.** The original brain keeps growing and solving more things, and not everything is solved yet. Expect rough edges, and expect the kit to get better over time.
- **If you edit a skill, test it cold.** Give a fresh session only the `SKILL.md` and a realistic ask, and fix what confuses it.

## 🧪 Not tested yet

These may work for you, but they are not tested and not promised:

| What | Not tested yet |
| --- | --- |
| Operating system | Windows, Linux |
| Cloud folder | Google Drive, Dropbox, iCloud Drive; two computers on one folder at the same time |
| Connected tools | Any skill with a task board, notetaker or product development tool connected to Claude |
| Other AI assistants | Any assistant other than Claude Code |

## License and credits

This kit is licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). That covers everything in this repository: scripts, skills and text. In plain words:

- **You may** use it, copy it and change it, for your own work. Using it for your own work at your company is allowed too: Gal gives that permission on top of the license.
- **Give credit** when you share it or something built from it: "Based on Gal's PM Second Brain Kit by Gal Lacks Froind", with this link: `https://gals-pm-2nd-brain-kit.vercel.app/?utm_source=credit&utm_medium=attribution`.
- **You may not** sell it, or sell a product, course or service built from it. For anything commercial, ask Gal first.
- **Your content is yours.** The license covers the kit's own files. The notes, people and terms you put into your brain are not part of it.
- **No warranty, no liability.** The kit is provided as it is. Gal is not liable for any use of it, for anything it produces, or for any content you choose to put into it or use with it. What you record, store and share is your responsibility.

Built by Gal Lacks Froind for the ProductX 2026 talk *One brain isn't enough*. The questionnaire idea came from the ProductX programme team.

Have questions or ideas? Reach Gal through the [kit's guide page](https://gals-pm-2nd-brain-kit.vercel.app/?utm_source=kit_readme&utm_medium=github#contact), or on the kit's [Issues page](https://github.com/Gal-f/pm-2nd-brain-kit/issues).
