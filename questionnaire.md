---
title: "The Eleven Questions"
type: reference
updated: "2026-12-29"
tags: []
summary: "The eleven setup questions, what each one generates, and space to answer them by hand."
---

# The eleven questions

Your answers become your brain's first files. There are two ways to answer:

- **Here.** Write under each "Your answer", save the file, run `/setup-brain` and tell it that your answers are in `questionnaire.md`.
- **In chat.** Run `/setup-brain` and it asks you in a few rounds.

Short answers are fine, and you can skip a question. Nothing is written to your other files before you approve. The examples are fictional.

## 1. Your company, your role, and the product or products you own

One line each, with your name.

**Generates:** the opening of `CLAUDE.md`, the Product table of the tag list, your first glossary entries.

Example: Jordan Morgan, Product Manager at Brightwell. I own Parcelry, delivery tracking for small shops.

**Your answer:**

## 2. The ten people you meet most

For each: name, role, team, and how your transcription tool misspells the name, if you know. Add a private "handle with care" note where one would help you.

**Generates:** `reference/people.md`, with the table of misheard names.

Example: Priya Raman, Engineering lead, Parcelry engineering. Often written as "Prior".

**Your answer:**

## 3. The groups and teams you work with

Engineering groups, design, customer success, sales, each with its lead.

**Generates:** the teams section of `reference/people.md`.

Example: Design, lead: Tomas Lind.

**Your answer:**

## 4. Twenty words a new hire would not understand on day one

Acronyms, internal tool names, jargon. Add a one-line meaning where you have one. Leave the rest blank and the brain marks them `[?]`; it does not guess.

**Generates:** the entries in your glossary files under `reference/terminology/`.

Example: POD: proof of delivery, a photo or signature when the parcel arrives.

**Your answer:**

## 5. The three to six domains those words fall into

For example your product, your industry, your tooling, go-to-market.

**Generates:** one glossary file per domain, listed in `reference/terminology.md`, and the Domain table of the tag list.

Example: Our product, Delivery and logistics, Internal tools.

**Your answer:**

## 6. The systems that hold knowledge the brain must point at but never copy

Wiki, product development tool, chat, shared drive, meeting recorder. For each: what lives there and a link.

**Generates:** `reference/sources.md`, and the "never duplicate external systems" rule in `CLAUDE.md` with your names in it.

Example: Wiki: the Handbook, https://example.com/handbook. Specs and decisions.

**Your answer:**

## 7. Your recurring meetings

Name, how often, who attends.

**Generates:** the recurring meetings table in `members/you/preferences.md`, with a file name for each meeting's notes.

Example: Parcelry weekly sync, weekly, with Priya Raman and Tomas Lind.

**Your answer:**

## 8. Your languages

The languages your meetings happen in, and the language your notes should be written in.

**Generates:** the language rule in `CLAUDE.md`.

Example: Meetings in English and Spanish. Notes in English.

**Your answer:**

## 9. What must never leave this folder, and what you may share

Raw transcripts, customer names, salaries, performance conversations. What is shareable: usually summaries.

**Generates:** the privacy rule in `CLAUDE.md`.

Example: Raw transcripts and customer names stay here. Summaries can be shared.

**Your answer:**

## 10. Optional: your personal task board

The tool, its link, and whether it is connected to Claude. Leave this blank if you have no board; you can add one later by saying "add my task board".

**Generates:** the task-board row in `reference/sources.md`, which `/start-day` and `/end-day` read.

Example: My to-do board, https://example.com/tasks, not connected.

**Your answer:**

## 11. Three questions you wish you could answer today without asking anyone

**Generates:** your first entries in `reference/open-threads.md`. In a month, ask the brain these three questions. That is your test of whether it works.

Example: Which shops asked for proof-of-delivery photos, and when?

**Your answer:**
