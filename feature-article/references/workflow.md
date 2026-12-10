# Workflow: one session, few turns, work batched

Contents: Step 0 read and brief, Step 1 the reporting file, Step 2 the pitch, Step 3 the plan, Step 4 the draft, Step 5 the rewrite, Step 6 the handoff, Step 7 fix, When something goes wrong.

Settings: inherit the caller's model and thinking level. Budget for a 6,000-word feature: 30 research tool calls, about 20 turns in total, one draft, one lint pass, one fix pass, one rewrite (boxes, the cut, the copy edit), one confirming lint. Halve the research budget under 2,500 words.

**Turn plan.** 1 to read and brief; at most 6 for research, the research files written in the last of them; 2 for the pitch and the plan, the plan lint in the second; 2 for the draft; 2 for the lint and the fix, every edit of the pass in one turn and the confirming lint in the next; 2 for the rewrite, boxes and the All in one turn and greening with the copy edit in the next, the lint after it; 1 for the handoff; 1 for the summary. A lint pass costs exactly two turns: never one edit a turn, never a turn that only looks at a file. The rewrite edits paragraphs in place and never rewrites a section or the file whole. After the handoff is written, print the summary and stop: no re-reading of the clean copy, no extra verification turn. Run the lint; do not read the scripts' source. Do not audit your own piece inside this session: the checking and editing audits are separate short sessions in a fresh context (`references/audits.md`).

**Batching rule.** One turn, many calls. Issue every independent read, search and write of a step together: four searches in one turn, three pages in one turn, the rows of the last batch in the same turn as the next batch of pages. Never poll, never wait, never re-read a file you wrote. Write each file once, then edit in place. A turn that carries more than three pages thinks for minutes and writes worse rows.

## Step 0: read and brief (1 turn)

In one turn, read `SKILL.md`, this file, your row of `references/genres.md`, only your language's row in `references/languages.md`, `references/format.md` and the five templates in `assets/`. Read `references/pitch.md` at Step 2, `references/structure.md` at Step 3 and `references/style.md` at Steps 4 and 5, each in the turn that starts the step. Intake as `SKILL.md` says: a complete task file is answered, an incomplete interactive request gets at most 3 questions with defaults. Write `brief.md` (copy `assets/brief.template.md`): subject, angle, why_now, reader, publication, language, words, reporting, narrator, tense, style_sheet, constraints, reviewer with a one-line reason, sources, assumptions.

**Reporting file.** `reporting:` is one of three levels, fixed now and never raised during the session:

- `notes`: the user's own reporting is in `research/inbox/` (notebook pages, transcripts, recordings, journals, photographs). The piece may describe what those notes record and may say "told me" for words the user heard and wrote down.
- `documents`: public records, reports, data, archives, transcripts of hearings, published interviews. No "told me". A scene is attributed to the record that holds it ("in the body-camera video", "she told the 911 dispatcher").
- `web`: search and page reading only. As for documents, and no scene is borrowed from another writer's retelling: open the record they describe, or name them for what they alone report.

At every level the session writes no sensation, gesture, thought or line of dialogue that no file records. Choose the genre and drive now, since they decide what to hunt for.

## Step 1: the reporting file (at most 7 turns, 30 tool calls)

Decide what is true, contested and unknown, and what was said, by whom, where recorded. Do not plan the piece yet.

1. With `reporting: notes`, read everything in `research/inbox/` first, up to 3 files a turn, and copy its quotes and details into `research/quotes.md` and `research/details.md` in the same turn, with page or time-stamp locators. The piece may use no quote or detail that is not in these two files.
2. Searches with the agent's web search tool (long results), up to 4 a turn. Sources that render well through a page reader: courtlistener.gov, law.cornell.edu and govinfo.gov for opinions and filings, sec.gov and other regulator sites, .gov and .edu pages, data portals, court and land registries, Google Books, JSTOR abstracts, archive.org, library and museum collections, prize and university pages for lectures and interviews. Sources that do not: Justia (syllabus only), pulitzer.org (JavaScript), login-walled press, old Time URLs. Wikipedia and other encyclopedias are a map for names, dates and sources, never the cited source for a load-bearing claim.
3. Next turns: at most 3 pages a turn with the agent's page reader (plain text), and in the same turn append the rows of the previous batch. Stop at 30 tool calls even if more could be found.

   Long documents (reports, hearings, transcripts): save each once to a scratch file and take what you need with grep (`grep -n -i -C 2 'phrase' file`), at most two reads a document, in the same turn. Never page through a report line by line. A document that needs more than that is taken from its executive summary or abstract.

   With `reporting: notes` the file comes first and the web only adds context: 4 sources or more for context, and every quotation and detail of the file in `quotes.md` and `details.md` before anything else is read.
4. Go one level down. A published piece of reporting is a source for what it reports; where it describes a document, a hearing or a dataset that is public, open that and cite it. Another journalist's notebooks and tapes are not available to you: say who reported a scene and that it is their account.
5. Files, written incrementally in `research/` (formats in `references/format.md`):
   - `sources.md`: id, type, citation, URL or shelf mark, access date, note.
   - `facts.md`, the ledger: one checkable claim per row with date, who, claim in one sentence, source ids, type, confidence, note. A = two independent sources or one official or primary record; B = one solid source, or two retellings that share one origin (name it); C = legend, the subject's own later telling, or a chain of telling that never reaches a witness. Ask of each row "how do we know?" and put the last link of the chain in the note. A superlative (first, only, largest, earliest) needs A. Conversions: `type: computed`, with the formula and the multiplier's source. Ids F900 and up are reserved for rows added while drafting. Copy exact wording into the row when a line will quote it.
   - `quotes.md`: one quotation per row: id, speaker, date, the words as they will be printed, a locator (page, URL, time stamp, notebook page), status, edits. A composite of two passages is two rows or a paraphrase. A false start dropped at a quotation's start is recorded in `edits`; a stammer or filler dropped inside the words is marked with an ellipsis. A voice is evidence: where the piece leans on how something was said, keep the stammer.
   - `details.md`: what a note, transcript, photograph or record holds of the senses: `D1 | the detail | locator | source`. A detail is one observable thing (the straw hat at the door, the smell of the river, a hand-painted sign, a figure with its unit), not a mood.
   - `people.md`: `N01 | name as printed | role | wants | treated as | right of reply | spelling`, where treated as is praised, described, criticized or accused, and right of reply is none, confirm facts or respond.
   - `timeline.md`: `date | who | event | F-id`, earliest first.
   - `open-questions.md`: `Q1 | question | what the sources say | action`, with action = say what is known and stop, hedge, ask the reviewer, or drop.
6. Done when (with `reporting: notes`: every quotation and detail of the file is in the two ledgers with locators, and 4 sources or more): 12 sources or more with 2 primary or official among them; every load-bearing claim graded A or B and every C-grade row marked as legend or own telling; 8 quotes or more with locators; 10 details or more for a piece with scenes, each with a locator; every person the piece will name in `people.md` with a verified spelling and a right-of-reply status; every dated event the piece needs in the timeline. For a piece that describes the present, the newest source is under six months old.

Never copy page text into the files. Claims, quotes, details only.

## Step 2: the pitch (1 to 2 turns)

The pitch is what an editor approves before a word is written (`references/pitch.md`). Write `pitch.md` from `assets/pitch.template.md`: the one-sentence pitch, why now, five headlines scored with the checklist, three deks, the lead (the id in the file of the moment, person or sentence that opens the piece), the ending in one line, the reader's "so what", the cards (Step 3 needs them), access and risks (who will be unhappy, what you lack). In an interactive session show the two best headlines and the pitch and let the user choose; in a non-interactive session choose by score and record the choice under `assumptions:` in `brief.md`.

Done when: the headline keeps only promises the piece can keep and is short by the publication's measure (write it in the frontmatter as `headline_words: 3-12` to enforce it); the dek is one sentence that names the subject and the angle (`dek_words: 10-30`, for example); the lead names an id in the file; the ending is a line you already have, or the plan names its type; every accusation has an A-grade row behind it or a named accuser on the record.

## Step 3: the plan (2 to 3 turns)

Write the frontmatter and every section's metadata in `article.md` exactly as in `assets/article.template.md`, then run the lint with `--plan` and fix what it lists. The plan is the piece; everything after it is execution. `references/structure.md` has the cards, the sequences, the lead, the nut and the endings.

**Genre and drive** (frontmatter `genre:` and `drive:`): one row of `references/genres.md`.

**Angle** (frontmatter): the subject, want, obstacle, stakes and dramatic question, filled as `references/genres.md` says for that drive. Two competing answers a fair reader could believe until late. A one-sentence controlling idea, in the reader's words: this is the nut. The misconception the piece overturns.

**Cards.** From `pitch.md`: every component of the piece as a line, each marked anchored (fixed in time: it must sit where it happened) or free (biography, explanation, argument: it can go anywhere). One anchored card beside one free card makes the juxtaposition the piece is built around; the rest assembles around that pair. A card nobody needs goes to the dustbin.

**Sequence** (`sequence:`): one of `references/structure.md`: chronological, frame, thematic, converging, escalation, argument, dialogue. Know the ending: `ending:` is `last word`, `callback`, `look back` or `open`, and the last section does it.

**Turns** (`turns:`): two or more sections where the reader's expectation flips: the revelation, the reversal of fortune, the hypothesis that fails, the counterexample. In a 6,000-word piece one comes before 40 per cent of the words.

**Reveals**: three to five `question = answer (Pnn)` items, one fact each (a semicolon means two), covering the thing itself, why it matters, the cost, the turn, the state of it now.

**Narrator** (`narrator:` absent, witness or participant) and `tense:` past or present. Absent means no "I" and no "told me".

**Sections** P01 and on, 300 to 900 words each, each with `part:` (lead, nut, scene, background, reflection, turn, ending), function, reveal, withhold, `turn: yes|no`, `scene: yes|no`, `reflection: yes|no`, `quotes:`, `facts:`, `details:`.
- The first section is the lead: a person in motion, an object, or a strange true sentence from the file. Never a date, a definition, a survey or "In recent years".
- The nut arrives inside the first 15 per cent of the words: one paragraph that says what the piece is about and why now. It is not labelled, and it does not give away the ending.
- Anecdote and reflection alternate: no more than two sections in a row without a step back, no more than one section of pure reflection in a row.
- Each reveal appears at its planned section and not before.
- The last section does what `ending:` says. The first sentence of a paragraph that changes time or place carries the reader across.

## Step 4: the draft (2 turns to write, 2 to pass the lint)

Write the prose in two chunks of sections, each chunk one edit, one paragraph a line.
- For the eye, not the ear: a median of 15 to 25 words a sentence, a few under 8, one in ten over 45, none over 60 (German minus 5 words, Vietnamese plus 5; `references/languages.md`).
- Describe only what the file holds, and tag it `[Dnnn]`. Where the record is thin, the piece explains and argues instead of describing. A scene built on a record names the record once in its section, in a clause: "the prosecutor's report", "the 911 recordings", "the body-camera video".
- Quotations of four words or more are copied from `quotes.md` with their `[Qn]` tag; a paraphrase carries no quotation marks. "Said" is the default verb. The writer's own interviews say "told me"; documents say "wrote", "told the police", "according to".
- Off the record stays out, and nothing infers it: an on-record half of an answer is printed without the conclusion the withdrawn half implies.
- A study is named at its first use (authors, journal or outlet, year); "researchers found" is not an attribution.
- Introduce before you refer: "a house" first, "the house" after. A pronoun has one possible owner.
- A fact tag anywhere on a paragraph covers its sentences; names listed in `names:` need no tag. Exact figures where they matter, round ones where they do not; at most 8 figures in a paragraph.
- The controlling idea is said once, in the nut, in the reader's words. A second statement is preaching.
- Fairness: the other side's best case appears in its own words, early enough to be believed.

Then, in one turn, run the lint and read its report; in the next, fix everything it lists in one turn of edits, in this order: structure first (lead, nut, reflection, turns), then facts, quotes, long sentences, repeated words, drift, adding any ledger row (F900 and up) in the same turn. A WARN you keep goes into `revision-log.md` with its reason, worded as the lint words it. Confirm with one more lint in the turn after.

```bash
python3 <skill>/scripts/lint_article.py article.md --facts research/facts.md --quotes research/quotes.md --details research/details.md --json audit/lint.json | tee audit/report.txt
```

## Step 5: the rewrite (2 turns)

The piece is now written; it is not yet done. "The way to do a piece of writing is three or four times over, never once" (McPhee). Four passes, in this order, each recorded in `revision-log.md`:

1. **Boxes** (`references/style.md`): read the whole draft and list every word or phrase that is not quite right or could be better: weak verbs, abstractions where the file holds a detail, thesaurus words, fad words, stacked hedges, intensifiers. Then replace each, from the dictionary's distinctions rather than a thesaurus; where nothing better occurs, delete.
2. **The All**: read the lint's repeated-word report. A distinctive word appears once unless it is a name or a term of art.
3. **Greening**: cut the planned share, 10 per cent unless the brief says otherwise. Study the finished piece for what can be left out: attach the head of one sentence to the tail of the next; remove every paragraph whose loss changes nothing; end sections earlier; if the planned ending limps, look back upstream for a better one. Cuts stay cut.
4. **Copy edit** (`references/style.md`): indirection, "the" before introduction, ambiguous quantity, pronouns without owners, that and which, dates and titles, the publication's own style sheet. With no sheet, write plain current prose by one dictionary, never an imitation of a house. Write the clean copy with `--clean` and read it as someone who was not there.

The four passes go out in two turns: boxes and the All in the first, greening and the copy edit in the second; the lint runs once, after the second. Both turns edit paragraphs in place and never rewrite a section or the file whole. Done when: the word count after the cut is within 10 per cent of `target_words`; the boxes list in `revision-log.md` is closed; the lint reports no WARN.

## Step 6: the handoff (1 turn)

`handoff.md` under 60 lines from `assets/handoff.template.md`, pointing to the files instead of repeating them: rubric, headline, dek and pitch; words before and after the cut; the date of the newest source when the piece describes the present; what is contested and the exact hedge used; anonymous sources with the agreed descriptions and the reason for each; the three things an editor should check first; three questions for the reviewer; risks (living persons, minors, unnamed sources, documents of unclear provenance). The checking packet in `check/`: `quotes.md` (every quotation with speaker, date and locator) and `claims.md` (every tagged claim with its row and grade) are written by the lint in the last lint run (`--packet check/`); write by hand `right-of-reply.md` (one draft message per person the piece criticizes or accuses: the specific assertions to confirm, a deadline; nobody is shown copy for approval) and `on-author.md` (what rests on the writer's own witness and cannot be checked). Append one line per pass to `revision-log.md`. Print a summary of 8 lines: sections, words before and after, lint result, accepted WARNs, the three things an editor should check first. Then stop.

## Step 7: fix, only when the caller has findings (a short follow-up session)

The caller reads `article.clean.md` against the files in `check/` and writes `audit/FINDINGS.md` (`number | section | finding | suggested fix`). A follow-up session reads `article.md`, the research files and that file, fixes in order of severity (wrong facts, then claims stronger than the ledger, then invented or borrowed detail, then structure, then the sentence), lowers claims to what the source says or adds the hedge, never adds a fact, a quote or a detail that is not in the files, runs the lint, and appends to `revision-log.md`. Done when every numbered finding is closed or declined with a reason. Do not re-audit.

## When something goes wrong

| Symptom | Likely cause | Fix |
|---|---|---|
| The lint lists fact, quote or detail ids not in the files | a number, a line or an image was written from memory | find the source and add the row (F900 and up), or cut the sentence |
| A quotation is reported as not in `quotes.md` | the quote was polished, or stitched from two places | copy the exact words, split it into two quotations with their own tags, or make it a paraphrase without quotation marks |
| The piece says "told me" or describes a room under `reporting: web` | the model wrote as if it had been there | attribute the scene to the record that holds it, or cut it; the session was never there |
| The nut arrives after 15 per cent | the lead ran long, or the background came first | cut the lead to the moment; move the step-back paragraph up |
| Three sections in a row carry no reflection | the piece informs and never says why it matters | add the paragraph that says why the reader is here, in plain words, once per stretch of action |
| A paragraph carries more than 8 figures | research gathered more data than a reader holds | keep the figures that carry the claim, round the rest, move the rest to `check/claims.md` |
| The ending summarizes or moralizes | the ending was written last, without a plan | take a source's last sentence, return to the lead's person or object, or look back upstream for the real last line |
| The piece reads as a lecture | the plan has no turn and no person | choose the sequence again (`references/structure.md`), put one person in the lead, add the turn |
| The cut removed the best material | greening started at the end instead of studying the whole | restore, then cut background and repeated statements first; the detail that surprised you stays |
| The research budget ran out before 12 sources | pages that render badly through the reader | switch to the source types in Step 1; take what the ledger has and say so in the handoff |
| The agent cannot run Python | no shell | the caller runs the lint and pastes `audit/report.txt` back into the session |
