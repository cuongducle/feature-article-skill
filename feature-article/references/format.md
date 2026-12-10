# Project files and formats

Contents: brief.md, research/sources.md, research/facts.md, research/quotes.md, research/details.md, research/people.md, research/timeline.md, research/open-questions.md, pitch.md, article.md, article.clean.md, check/, audit/, revision-log.md.

One directory per piece. Ids are stable across files: `S01..` sources, `F001..` facts (F900 and up for rows added while drafting), `Q1..` quotes, `D1..` details, `N01..` people, `P01..` sections.

## `brief.md`

Copy `assets/brief.template.md`. Fields: subject, angle (what the piece says about the subject, in one sentence), why_now, reader (publication, who, what they already believe, what they misunderstand), language, words, reporting (notes, documents or web), narrator (absent, witness or participant), tense, style_sheet (the publication's, or none), constraints (legal, embargo, length, refusals), reviewer (a named person or role, with a one-line reason), sources, assumptions, references (pieces the user admires, optional).

## `research/sources.md`

```
| id | type | citation | url or shelf mark | accessed | note |
| S01 | primary | Complaint, S.E.C. v. Ponzi, 1920 (Mass. Dist. Ct. file) | https://... | 2026-12-10 | payments out |
```

`type` is primary (court record, letter, contemporaneous press, ledger, transcript), secondary (book, article built on records), tertiary (encyclopedia, recap), or provided (the user's own notes in `research/inbox/`).

## `research/facts.md` (the ledger)

```
| id | date | who | claim | source | type | confidence | note |
| F001 | 1920-07-26 | Ponzi | stopped taking new investments at noon and offered an audit | S01, S04 | primary + secondary | A | S01 gives the time; S04 the date; how we know: the court file |
```

One checkable claim per row; `who` is the person or entity the claim is about (the timeline is grouped by it); `confidence` A = two independent sources or one official or primary record, B = one solid source or two retellings with one shared origin (name it), C = legend or the subject's own telling; `note` holds disagreement, whether a hedge is needed, and the last link of the chain of knowing. Conversions: `type: computed`, formula and multiplier source in the note.

## `research/quotes.md`

```
| id | speaker | date | words | locator | status | edits |
| Q1 | Rose Ponzi | 1920-08 | I never asked where the money came from. I was afraid he would stop. | S04 p. 212 | document | none |
```

`words` is the quotation as it will be printed, verbatim. `locator` is a page, a URL with a paragraph, a time stamp, or a notebook page. `status` is `on record`, `background` (with the description agreed, as in "a former clerk"), `document`, or `own interview` (the user's; the locator names the file and the time stamp). `edits` records fillers and false starts removed and any bracketed change; anything beyond that is a new row or a paraphrase.

## `research/details.md`

```
| id | the detail | locator | source |
| D1 | a straw hat hanging on the handle of the School Street door | S04 p. 203 | S04 |
```

One observable thing per row: seen, heard, touched, smelt, or measured with its unit. A mood, an atmosphere or what someone "must have felt" is not a detail.

## `research/people.md`

```
| id | name as printed | role | wants | treated as | right of reply | spelling |
| N01 | Charles Ponzi | the subject | to be somebody | accused | respond (convicted of mail fraud; court record) | S01 |
```

`right of reply` is `none`, `confirm facts` (a person described) or `respond` (a person criticized or accused). One row for every person the piece names.

## `research/timeline.md`

`date | who | event | F-id`, earliest first, one combined chronology.

## `research/open-questions.md`

`Q1 | question | what the sources say | action` with action = say what is known and stop, hedge, ask the reviewer, or drop.

## `pitch.md`

Copy `assets/pitch.template.md`. Eight parts: the one-sentence pitch, why now, five headlines scored with the checklist in `references/pitch.md`, three deks, the lead (an id in the file), the ending in one line, the reader's "so what", the cards with `anchored` or `free`, access and risks.

## `article.md`

The plan and the piece in one file. Skeleton in `assets/article.template.md`. The frontmatter below illustrates a piece about a person; the second shows a subject that is a question.

```
---
headline: The Proof Was Real
dek: Thousands of careful Bostonians handed their savings to a man with no business behind his door. The ledgers still explain why.
rubric: a reporter at large
genre: investigation
drive: character
language: en
target_words: 5000
reporting: documents
narrator: absent
tense: past
names: Charles Ponzi, Rose Ponzi, Boston, School Street
lead: D1
protagonist: Charles Ponzi
want: to be somebody
obstacle: the arithmetic
stakes: the savings of the people in line on School Street
competing_answers: a con man from the first note; a dreamer who half-believed his own machine
question: why did thousands of careful people hand their savings to a man with no business behind him, and who paid?
controlling_idea: every dollar of proof they were shown was real, and every dollar of it came from the next person in line
misconception: I would never fall for it
sequence: frame
ending: last word
turns: P04, P09
reveals: how was he paying the fifty per cent? = with later investors' money (P05) || how big did it get? = about a million dollars a week by July (P06) || what did the crash cost? = under thirty cents on the dollar (P11) || what happened to him? = prison, deportation, a Rio charity ward in 1949 (P12)
---
```

```
---
headline: Why the Young Died
dek: The 1918 influenza killed the people a pandemic is supposed to spare. A body kept in a closet for eighty years settled the argument.
rubric: annals of medicine
genre: explainer
drive: question
language: en
target_words: 3500
reporting: web
narrator: absent
tense: past
names: 1918, Camp Devens, Philadelphia, Johan Hultin, Jeffery Taubenberger
lead: F014
protagonist: the question of why the 1918 influenza killed healthy twenty-year-olds
want: the mechanism
obstacle: a virus leaves no trace in the records of 1918; the answer had to wait for preserved tissue and modern genetics
stakes: the same immune response sits in every reader
competing_answers: the virus was uniquely vicious; the victim's own immune system was
question: what killed the young adults of 1918, the virus or the body's answer to it?
controlling_idea: the stronger the immune system, the worse the storm
misconception: a pandemic kills the old and the weak
sequence: chronological
ending: callback
turns: P03, P07
reveals: who died in 1918? = healthy adults aged 20 to 40, not the old (P02) || what was the first explanation, and why did it fail? = a bacterial infection that antibiotics would later not explain (P04) || what did the 1918 genome prove, and when? = an avian-like virus recovered from preserved tissue in 2005 (P08) || what killed them? = an overreaction of a young immune system, a cytokine storm (P09)
---
```

A section:

```
## P01 | The window | 380
part: lead
function: put the reader in the queue on the last morning
reveal: one man paid out over a million dollars in a day, in cash, in public
withhold: that there is no business behind the door
turn: no
scene: yes
reflection: no
quotes: [Q1]
facts: [F045, F048]
details: [D1, D2]
Work shirts. Bank books. Fists full of cash, four abreast from City Hall down School Street. [D1][F045]
By ten in the morning the line had doubled, and a clerk in a straw hat stood at the door counting bills into outstretched hands. [D2]
...
```

Optional frontmatter: `rubric:` (the publication's section, where it has one), `style:` (a house sheet the lint knows, e.g. `new-yorker`, only for a piece aimed at that house), `headline_words: 3-12` and `dek_words: 10-30` (the publication's measures; the lint enforces them when set and otherwise only reports the reference magazine's).

Parser rules: section headers `## Pnn | title | target-words`; metadata lines are `lowercase_key: value` between the header and the first prose line; prose is one paragraph a line and runs until the next header; a tag anywhere on a paragraph covers the paragraph; `turn: yes` in the metadata is what the lint counts, never a word in the prose; a quotation is text inside “ ” or " " („ “ in German, 「 」 in Japanese).

## `article.clean.md`

Written by the lint's `--clean`: headline, dek, then the prose without tags or metadata, sections separated by a line with one asterisk. This is the copy for the editor and the reader.

## `check/`

The checking packet for a checker who was not there: `quotes.md` and `claims.md`, written by the lint's `--packet` from the tags; `right-of-reply.md` and `on-author.md`, written by hand, as Step 6 of the workflow describes them.

## `audit/`

`report.txt` and `lint.json` from the lint; `FINDINGS.md` written by the caller (`number | section | finding | suggested fix`); (`references/audits.md`).

## `revision-log.md`

One line per pass: date, pass, sections touched, what changed or why nothing changed. The boxes list and the cut are recorded here, with the word count before and after.
