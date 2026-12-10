# feature-article

An Agent Skill that pitches, plans, writes, rewrites and fact-checks a long-form journalism piece in any language: reported feature, profile, investigation, explainer, essay or personal history, criticism, interview, at the standard of a top magazine. Its rules come from how The New Yorker's writers and checkers work (McPhee on structure, boxes and omission; Canby and Helfand on checking; Glass on anecdote and reflection) and from measurements on the magazine's own pages. It names no agent and no model: it works with any coding agent that can search the web, read a page, write files and run a shell command, on a model that reasons well.

## What it does

One non-interactive session, about 26 model turns: a brief with a bounded intake (at most 3 questions, each with a default) and one decision that bounds everything else, the reporting file: the user's own notes and transcripts, public documents, or web search only. Research goes into a graded fact ledger, a quotes file with a locator for every quotation, and a details file that holds only what some record records. The pitch comes before the plan (section or rubric, a short headline, a one-sentence dek, the lead taken from the file, the ending known in advance), then a plan of sections with cards, sequence, turns and reveals, the draft in three chunks, four rewrite passes (boxes, repeated words, a ten per cent cut, the copy edit), and a handoff with a checking packet and a right-of-reply draft for every person the piece criticizes.

The standard taken from the magazine is its proof, structure and revision, not its habits: the spelling sheet, the headline length and the department names are opt-in, and the lint reads each language's own number convention (1,000 or 1.000).

Every paragraph carries `[Fxxx]`, `[Qn]` and `[Dnn]` tags that must exist in the files, and the lint refuses the one error a model can make that a human writer cannot: a scene described as if the writer had been there. The lint is the only gate inside the session; two optional audits in a fresh context (the checker, the editor) review the piece before a human does.

## Install

```bash
git clone https://github.com/cuongducle/feature-article-skill.git
cp -r feature-article-skill/feature-article <your agent's skills directory>
```

Or install the packaged file `dist/feature-article.skill` (a zip with the skill folder).

Requirements: Python 3.9+ standard library only for the scripts. Research needs a web search tool and a page reader; without them, put the notes and documents in `research/inbox/`. No model API keys: the audits run as a session of the same agent, not as scripts calling an endpoint.

## Run

```bash
mkdir my-piece && cd my-piece
cp <skills directory>/feature-article/assets/TASK.template.md TASK.md   # fill in subject, angle, genre, reader, language, length, reporting file, reviewer
# start a non-interactive session of your agent in this directory with the skill loaded and TASK.md as the prompt
python3 <skills directory>/feature-article/scripts/grade_eval.py . --id 1 --transcript <transcript.jsonl>   # optional grading
```

## Layout

```
feature-article/
├── SKILL.md                 one page: intake, workflow, session checklist, commands, resources, terms
├── references/              workflow, formats, genres (8), structure, pitch, style, audits, craft (the why), languages, agents
├── assets/                  TASK, brief, pitch, article and handoff templates
├── scripts/                 lint_article.py (local gate: structure, tags, verbatim quotations, figures against the ledger, presence, style sheet), grade_eval.py
└── evals/                   evals.json (4 scenarios, 100 assertions), trigger_queries.json, a test reporting file, method and results
```

## License

MIT. The skill writes no scene, quotation or sensation that no file records; what it cannot source it attributes, hedges or cuts.
