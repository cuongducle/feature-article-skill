---
name: feature-article
description: "Writes and fact-checks long-form journalism at magazine standard, in any language: reported features, profiles, investigations, explainers, essays, criticism, interviews and personal-history pieces built on a reporting file, a graded fact ledger and verbatim quotes. Not for fiction or screenplays, news briefs under about 800 words, press releases, marketing or SEO copy, school essays, academic papers, or scripts for video or audio. Use it whenever the output is a non-fiction article meant to be read, even if the user says only 'article', 'bài báo', 'piece', 'write about X' or 'turn my interviews into a story' without naming a genre; also for an existing article or draft: fact-check it against notes or a transcript, critique, edit, or cut it by a set share, even for 'cut this draft by a third'. Trigger phrases: 'feature article', 'long-form piece', 'magazine piece', 'profile of X', 'reported piece', 'investigative article', 'New Yorker style', 'personal history from my notes', 'cut a draft'."
license: Complete terms in LICENSE.txt
metadata:
  version: "1.3.0"
  requirements: "Python 3.9+ standard library for the scripts; any coding agent that can search the web, read a page, write files and run a shell command"
---

# Feature article

Write a piece, not a post. An article is a promise kept under check: every scene comes from the reporting file, every quote is word for word, every figure traces to a ledger row, and the sequence was chosen before the first sentence was written. Reply to the user in their language; keep file names, keys and ids in English.

## Intake

Five items decide the piece: the subject, the angle (what the piece is about, in one sentence), the reader and the publication with its style sheet, the language and the length, and the reporting file: the user's own notes, transcripts and documents in `research/inbox/`, or public sources found by search. The reporting file bounds the genre: scenes need notes, "told me" needs the writer's own interviews, a first-person narrator needs a record of having been there. A task file that states them counts as the answers: ask nothing, and record any remaining assumption in `brief.md` under `assumptions:`. In an interactive session where they are missing, ask in one message, at most 3 questions, each with a proposed default; a default answers language, length and reader, so ask only about the subject, the angle and the reporting file. If the subject itself is missing, stop and ask. If the search finds no reliable sources, say so instead of padding the ledger.

## Workflow

Read `references/workflow.md` now and follow its seven steps in order. Budget for a 6,000-word feature: 30 research tool calls, about 20 turns, one draft in two chunks, one lint pass, one fix pass, one rewrite. One turn, many calls: every independent read, search and write of a step goes out together; never poll, never wait, never read a script's source, write each file once and edit in place.

| Step | Freedom | What the step decides | Done when |
|---|---|---|---|
| 0 Brief | high | subject, angle, reader, language, length, reporting file, reviewer | `brief.md` written |
| 1 Reporting file | high | what is true, contested, unknown; what was said and seen, and where recorded | done-when list in the workflow: sources, graded ledger, quotes with locators, details, people, timeline |
| 2 Pitch | high, scored by checklist | rubric, headline, dek, the one-sentence pitch, the lead, the ending | `pitch.md` written; the lead is an id in the file |
| 3 Plan | medium: template plus lint | genre, drive, cards, sequence, sections, turns, narrator | `lint_article.py --plan` clean |
| 4 Draft | medium: template plus heuristics | the prose | full lint clean, or WARNs accepted in `revision-log.md` |
| 5 Rewrite | medium: four passes | boxes, repeated words, the cut, the copy edit | words after the cut within 10 per cent of target; lint clean |
| 6 Handoff | medium | clean copy, checking packet, right-of-reply drafts, questions for the editor | `handoff.md`, `check/` and `revision-log.md` written; then the session stops |

## Session checklist

Copy this into your first response and tick it as you go. A tick means the check passed, not that the step was attempted; if a check fails, go back to its step before moving on.

- [ ] Intake closed: no open question, or at most 3 asked with defaults; brief written with its `assumptions:` line; genre, drive and `reporting:` chosen
- [ ] Ledger: every load-bearing claim graded A or B; every C-grade row marked as legend or own telling; every superlative has an A row; for a piece about the present, the newest source is under six months old
- [ ] Quotes: every quotation of four words or more is verbatim in `research/quotes.md` with speaker, date and locator; no composite quote; every trim marked or recorded; anonymity recorded with its reason; nothing inferred from an off-the-record answer
- [ ] Details: every descriptive detail is in `research/details.md` with a locator; nothing is sensed, thought or said that no file records
- [ ] People: every person the piece names is in `research/people.md` with a checked spelling and a right-of-reply status
- [ ] Pitch: 5 headlines scored, the chosen one short by the publication's measure and keeping only promises the piece keeps; 3 deks (standfirst, subhead or sapo); the lead is an id in the file; the ending is a line you already have
- [ ] Plan: `lint_article.py article.md --plan` reports no WARN
- [ ] Draft: the full lint reports no WARN, or each accepted WARN is explained in `revision-log.md`
- [ ] Structure: the lead is a moment, person or strange true sentence; one nut inside the first 15 per cent of the words; a reflection at least every third of the piece; two turns
- [ ] Rewrite: boxes listed and replaced; repeated distinctive words removed; the piece cut by the planned share (10 per cent unless the brief says otherwise) and not refilled
- [ ] Fairness: every person criticized or accused has a right-of-reply draft; the other side's best case is in its own words; sources disagree openly where they disagree
- [ ] Handoff, checking packet and revision log written; summary printed

## Commands

Script paths below are relative to this skill's directory. The scripts need Python 3.9+ and its standard library only; run them, do not read them.

```bash
python3 <skill>/scripts/lint_article.py article.md --plan --facts research/facts.md --quotes research/quotes.md --details research/details.md
python3 <skill>/scripts/lint_article.py article.md --facts research/facts.md --quotes research/quotes.md --details research/details.md --json audit/lint.json | tee audit/report.txt
python3 <skill>/scripts/lint_article.py article.md --facts research/facts.md --quotes research/quotes.md --details research/details.md --clean article.clean.md --packet check/   # after the rewrite: the copy without tags and the checking packet
```

The lint is the only gate inside the session. After it ends, the caller reads the clean copy against the files in `check/`, writes `audit/FINDINGS.md` if something is wrong, and starts the short fix step at the end of the workflow. Two optional audits for the caller, the checker and the editor, are described in `references/audits.md`; they never run inside a session.

## Resources

Read each file only at the moment it is needed.

| File | Read it |
|---|---|
| `references/workflow.md` | now; it holds every rule of the seven steps and the done-when lists |
| `assets/TASK.template.md` | when the caller writes the task; `assets/brief.template.md`, `assets/pitch.template.md`, `assets/article.template.md`, `assets/handoff.template.md` | when you create those files |
| `references/genres.md` | at intake, your genre's row only; it decides what reporting file the piece needs and what to hunt for |
| `references/pitch.md` | at Step 2, before writing a headline; it holds the evidence, the headline and dek checklists and the pitch |
| `references/format.md` | at Step 1 before the first ledger row, and at Step 3 before the plan |
| `references/structure.md` | at Step 3, before the cards and the sections |
| `references/style.md` | at Step 4 for the sentence, and at Step 5 for the boxes, the cut and the copy edit |
| `references/languages.md` | at Step 3, your language's row only |
| `references/craft.md` | only when a gate fails and the fix is not obvious, or two versions of a paragraph compete |
| `references/agents.md` | only when the agent lacks a tool, has a small context window, or runs without a shell |
| `references/audits.md` | caller only: the briefs for a short checking or editing session in a fresh context after the piece is written |
| `evals/README.md`, `evals/evals.json`, `evals/trigger_queries.json` | when changing this skill: the scenarios, the assertions, the baseline and the pass conditions |
| `scripts/grade_eval.py` | run it on a finished project to grade it against the assertions (`python3 <skill>/scripts/grade_eval.py PROJECT --transcript <transcript.jsonl>`); the caller's job, not the session's |

## Terms

One word per thing. **Subject**: what the piece is about, a person, event, question, system, place, idea or work. **Angle**: what the piece says about the subject, in one sentence. **Reporting file**: everything on record, the user's notes or public documents. **Ledger**: `research/facts.md`, one claim per row with sources, a grade and how we know. **Quotes file**: `research/quotes.md`, one verbatim quotation per row with a locator. **Detail**: one observable thing a record holds, as a row of `research/details.md`. **Pitch**: the rubric, headline, dek and one-sentence pitch an editor approves. **Dek**: the sentence under the headline (a standfirst, subhead or sapo). **Card**: one component of the piece, written as a line of the pitch. **Nut**: the paragraph that says what the piece is about and why now. **Anecdote**: a sequence of actions. **Reflection**: the writer's step back that says why the reader is here. **Turn**: a section where the reader's expectation flips, declared per section. **Reveal**: a specific fact the piece gives at a planned section. **Box**: a word or phrase marked for a better one. **Greening**: cutting a finished piece by a set share. **Check packet**: `check/`, what a checker needs. **Right of reply**: the specific assertions sent to a person before publication. **On author**: a statement that rests on the writer's own witness and cannot be checked. **Done-when**: the list that ends a step.

## Rules the lint cannot check

- **The standard, not the house**: what is taken from the reference magazine is its standard of proof, structure and revision. Its own habits (spelling, headline length, department names) are not in this skill; write in the publication's own style.
- **The pitch comes before the plan**: the headline names the subject, is short by the publication's measure (the reference magazine's median is 6 words) and keeps only promises the piece keeps; the dek is one sentence naming subject and angle; the lead is a moment already in the file; the ending is known before the first sentence (McPhee 2013).
- **Structure comes from the material** (McPhee 2011, 2013): cards sorted until an order appears, an anchored card beside a free one, chronology where it exists and themes where it does not, white space saying what the writer should not. Anecdote and reflection alternate; a piece with only one of them fails (Glass).
- **A scene is written only from a record** (Canby 2002; the Malcolm case): the session was never there. What no note, transcript or document holds is not written; another reporter's scene is named as theirs, and a scene built on a record names the record once in its section. An answer given off the record leaves no trace and no inference.
- **Say what you know** (Helfand 2025): when sources disagree, print the narrower true statement rather than a hedge; hedge once, where it belongs; a superlative needs two sources or a record.
- **Nobody approves copy** (Canby): sources confirm facts and flag errors; they do not edit. People the piece criticizes get the specific assertions to answer before publication: a controlled explosion before, not after.
- **Order of telling creates the feeling** (Brewer and Lichtenstein 1982; Knobloch et al. 2004): curiosity, suspense, one genuine turn; never the inverted pyramid outside a brief.
- **Four drafts, never one** (McPhee 2013, 2015): the first whole, the second aloud, the third stripped, the fourth in boxes; then green ten per cent.

## Dependencies

Python 3.9+ with the standard library only (`python3 --version`; nothing to install). A web search tool and a page reader for research; if the agent has none, the caller provides documents in `research/inbox/`. Optional: the publication's style sheet, as text.

## Runner

The session runs on whatever agent and model the caller uses. Start it as a non-interactive session in an empty project directory with `TASK.md` as the prompt, on a model that reasons well; the exact command belongs to the agent's own documentation. `references/agents.md` covers agents without a tool, with a small context window, or without a shell.
