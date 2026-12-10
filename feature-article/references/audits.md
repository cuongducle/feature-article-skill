# The checking session and the editing session (optional, after the piece is written)

The magazine separates the writer from the checker and the editor. The session wrote the piece; these two short sessions of the same agent in a fresh context play the other two roles. They are not part of the default pipeline: the lint is the default gate, and the human editor and checker are the default judges. An audit that runs inside the writing session competes with it for attention and rate limit.

The caller starts each one in the project directory with its brief here as the prompt. Budget: about 10 turns each, no research, no edits to the article; each writes `audit/FINDINGS.md` and stops.

```bash
python3 <skill>/scripts/lint_article.py article.md --facts research/facts.md --quotes research/quotes.md --details research/details.md --json audit/lint.json | tee audit/report.txt   # the caller runs this first
```

## Why a fresh session

A model judging a piece it just wrote defends its own choices. A fresh context has only the files, so it reads the lines the way a checker and an editor will.

## Audit 1: the checker

Reads `article.md`, `research/facts.md`, `research/quotes.md`, `research/details.md`, `research/people.md`. The magazine's rule is to take the piece apart and put it back together again (Canby 2002): every name and date first, and then whether the writer read the report correctly.

1. Run the lint first; it already checks that tags exist, that quotations are verbatim, and that each figure is in the rows its paragraph cites. Its findings go into `FINDINGS.md` as they are.
2. For each tagged sentence, classify it: SUPPORTED (the rows entail it), EMBELLISHED (the facts are right but the sentence adds an image, a sensation, a motive or a feeling no row documents), EXAGGERATED (a bigger number, certainty where the ledger hedges, a C-grade claim without "by his own account" or "the story goes"), NOT_COVERED (the cited rows say nothing about it), CONTRADICTED (the rows say otherwise). Read the sentence against the row's claim, date, confidence and note; open `research/quotes.md` when the line quotes someone.
3. For each detail tag, read the row and the sentence built on it. A gesture, a room, a smell or a thought that is not in the row is EMBELLISHED; a thought nobody recorded in their own words is the finding the magazine cares most about.
4. Ask "How do we know?" of every load-bearing claim and name the last link of the chain: a witness, a record, or a retelling. A chain that ends in a retelling is a finding; print the narrower true statement or hedge.
5. Hunt the "too good to check" facts: a first, an only, a largest, a record; a coincidence; a round number; the quotation that is too perfect. Each needs an A row.
6. Logic and fairness, which fell to the checkers under deadline (Canby 2002): does the framing follow from the evidence, is a side of the story missing, does a criticized person get their best case, are quotations used as they were meant?
7. The right-of-reply list: every person criticized or accused has a draft in `check/right-of-reply.md` that names the specific assertions; nobody is shown copy to approve.
8. Quotations: one that begins after a false start or drops a stammer carries an ellipsis or an `edits` entry; an answer given partly off the record appears only as its on-record words, with no inference from the rest. For a piece that describes the present, the date of the newest source is stated.
9. Scenes under `reporting: web` or `documents:`: each section built on a record names that record once, in a clause, so the reader knows who saw it.

Most lines pass. EMBELLISHED is where writers get attacked by the people they wrote about; keep only what a source documents, or frame it as the writer's reading ("he writes later that..."). Read questions, fragments and rhetorical lines as rhetoric, not as claims.

## Audit 2: the editor

Reads `article.clean.md` only, as a reader who was not there. Write findings on: the lead (does the first sentence make a promise the piece keeps?); the nut (does the reader know by 15 per cent what this is about and why now?); the stretch where the reader stops (name the paragraph); the turns (does any expectation flip?); the reflection (is it said why this matters, once, in plain words?); the ending (a last word, a callback, a look back or an open question, and not a summary?); length (what to green, in paragraphs); fairness (who will be unhappy, and are they answered); the headline and the dek (do they keep the piece's promises?).

## Writing `audit/FINDINGS.md`

One numbered line per item: `number | section | finding | suggested fix`. Facts first (wrong numbers, dates, attributions, invented or borrowed detail), then claims stronger than the ledger, then structure (the nut late, a dead stretch, a missing turn), then the sentence. Close with the lines you considered and declined, so the fix session does not reopen them.

Then start the fix step at the end of `references/workflow.md` only if there is a numbered finding. Do not loop the audit until it is clean: a reasoning judge moves some verdicts between readings, and a loop that chases a clean read overfits the judge. Fix every CONTRADICTED and EXAGGERATED line, decide each EMBELLISHED line by hand, accept the rest as read.
