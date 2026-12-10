# Language notes

The numbers are starting points, scaled from the English measurements and from cross-language syllable rates (Pellegrino, Coupé and Marsico 2011), not measurements of each language's prose. Measure the publication's own text (the median sentence, the paragraph) and set the budget accordingly.

| Language | Sentence median | Ceiling | Quotation marks | Attribution | Watch for |
|---|---|---|---|---|---|
| English | 15 to 25 words; one in ten over 45 | 60 words | “ ”, ‘ ’ inside | said; told me for the writer's own interviews | the publication's sheet (the reference magazine's is an opt-in in `style.md`); "the" before introduction |
| German | 12 to 22 words | 55 words | „ “, ‚ ‘ inside | sagte, schrieb; erzählte mir | one subordinate clause a sentence, split the second; formal address; corrections on request and suspects unnamed in most outlets (Press Codex) |
| Vietnamese | 15 to 25 tokens | 65 tokens | “ ”, ‘ ’ inside | nói, cho biết, kể; kể với [tên báo] for the writer's own interviews | Sino-Vietnamese abstractions in a row; initials for suspects in most outlets; the Press Law and the 2016 code of ethics of the journalist |
| Japanese | 25 to 45 characters; one in ten over 80 | 110 characters | 「 」, 『 』 inside | と話した, と語った; 〜と語る for the writer's own interviews | indirect quotation (〜と説明した) is the norm and is not checked as a quote; suspects are named, juveniles are not |
| Chinese | 25 to 45 characters; one in ten over 75 | 100 characters | “ ”, ‘ ’ inside | 说, 表示, 写道, 据…报道; 告诉记者 for the writer's own interviews | the official-notice style (新华体) creeps in; a surname and 某 for suspects in police notices; 据称, 据悉 as hedges |

## Structure travels, wording does not

The workflow stages and the gates are language independent. What changes:

- Numbers: English writes 1,000 and 1.5; German and Vietnamese write 1.000 and 1,5, and the lint reads each convention from `language:` (nghìn, triệu, tỷ, phần trăm; Tausend, Millionen, Milliarden, Prozent). Use one convention in the ledger and in the piece.
- The quotation threshold: the lint checks quotations of four words or more (six characters or more in Japanese and Chinese); titles, scare quotes and names stay exempt.
- Honesty markers: add the language's hedges to the `LANG` table in `scripts/lint_article.py` if the lint reports zero while the piece clearly hedges.
- Names and dates: the "factual sentence" heuristic looks for digits and capitalized names; it is weaker in scripts without capitalization, so tag every sentence that carries a fact.
- The first-person guard reads "told me" and the verbs of being there; add the language's phrases to the `own` list in the `LANG` table when a piece uses them.

## Translation pass

When the piece is written in one language and published in another, run the lint on the published language with its own budget. Translate paragraph by paragraph, not sentence by sentence. Quotations follow the publication's rule: translated quotations keep the original in `research/quotes.md`, with the translation noted in `edits`, and the lint is run on the language of the quotation marks it can see, or with `--quotes` on the translated ledger.
