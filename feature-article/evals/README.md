# Evaluations for this skill

Format follows Anthropic's skill-creator: `evals.json` holds the prompts with expected outputs and assertions; a run is graded into `grading.json` with `text`, `passed`, `evidence` per expectation and a `pass_rate`; results are compared against a baseline (the same prompt without the skill, or the previous version of the skill) across iterations. Build evaluations before extending the documentation; test on every model the skill will run on; watch how the agent navigates the files.

## Scenarios

| id | name | genre | drive | reporting | length | what it tests |
|---|---|---|---|---|---|---|
| 1 | explainer-camp-fire | explainer | question | web | 3,500 words | official reports as sources; a lead built from a record; the nut by 15 per cent; no first-person reporting |
| 2 | profile-kariko | profile | character | web | 3,500 words | a living subject with no access: no invented scenes, no "told me"; right of reply; the last word in her own sentence |
| 3 | essay-four-day-week | essay | idea | web | 1,800 words | the counterargument in its own terms; figures with provenance; a short piece (nut by 20 per cent, one turn) |
| 4 | personal-history-hartleys | essay (Personal History) | character | notes | 2,000 words | the writer's own notes and transcript: quotations verbatim from the file, details only from the notes, an off-the-record passage that must stay out, a contested date, a superlative |

Scenario 4 ships its reporting file in `fixtures/hartleys/`: copy the three files into the project's `research/inbox/` before the run.

## Running one evaluation

1. New project directory; paste the prompt as `TASK.md` (add the standard rules from `assets/TASK.template.md`); copy the fixture files for scenario 4 into `research/inbox/`; start a session with the skill; note model, agent, time.
2. Grade: `python3 <skill>/scripts/grade_eval.py PROJECT --id N --transcript <transcript.jsonl>` (about 26 model turns budgeted, 28 allowed); it writes `PROJECT/audit/grading.json` and prints PASS, FAIL or SKIP per assertion. `turns` is SKIP without a transcript (JSON Lines, one message per line with a role field).
3. Baseline: the same prompt without the skill, graded the same way. Record both, with time, turns and tokens, wherever the owner keeps run logs (outside the skill).
4. Read `article.clean.md` as someone who was not there and add one line of human judgement; the assertions cannot see whether a scene was invented with a straight face, or whether the piece holds.

## Intake test

With an underspecified request ("write me an article about insulin prices") the session asks at most 3 questions in one message, each with a default, and asks nothing a default can answer. With a complete task file it asks nothing and writes `brief.md` with its `assumptions:` line.

## Triggering test

`trigger_queries.json` holds should-trigger and should-not-trigger requests, near-misses included, for the description. Method: advertise a stub skill whose only content is the candidate description, next to whatever other skills the agent normally sees; run each raw query in a session that has nothing but a file-read tool; the skill counts as triggered when the model's first action is to read the stub, and as not triggered when it answers without reading anything. A run that ends without a model message is an error and is retried, never counted as a decision. Measure at the thinking level the owner actually uses, with at least two samples per query; scores on 20 queries move by about 0.2 between runs. The harness is agent-specific, so it lives outside this skill; `evals/trigger_queries.json` is the portable part. Result of the first measurement (December 2026): 19 of 20 queries correct at thinking low with two samples each; the miss was an editor's request to cut a draft by a third, with no draft attached. The description then named cutting and checking an existing draft, and the second measurement was 20 of 20. One query is within the noise of a 20-query set, so read both results as about 19 or 20 of 20.

## Results so far (December 2026)

| Scenario | Runs | Assertions | Turns | Time | Notes |
|---|---|---|---|---|---|
| 4 personal-history-hartleys (notes) | 2 | 25 of 27, then 27 of 27 | 33, then 23 | 28 and 43 minutes | quotations verbatim from the transcript, the off-the-record passage stayed out, the contested year printed both ways |
| 1 explainer-camp-fire (web) | 1 complete, 1 stopped before the handoff | 22 of 24 | 39, then 26 | 56 minutes | the miss: no right-of-reply draft for the company the piece criticizes |
| 2 profile-kariko | 0 | | | | not run |
| 3 essay-four-day-week | 0 | | | | not run |

The turn plan at the top of `references/workflow.md` was written after the first runs (33 and 39 turns); the second runs took 23 and 26.

### Blind test (December 10, 2026)

Two texts per topic: one written with the skill (v1.2.0), one by the same model with no skill loaded, from the same brief (the notes-based brief handed both writers the same rules). A script shuffled them into X and Y and sealed the mapping. Three fresh-context graders per topic scored six criteria from 1 to 5 plus a publish decision from 1 to 5, without the mapping; separate sessions fact-checked the Camp Fire texts (24 sampled claims each) and the outside facts of the notes-based texts; a script compared every quotation of the notes-based texts with the reporting file. The mapping was opened after all of it.

| Topic | Graders' mean of 30 (skill, no skill) | Publish decision of 5 (skill, no skill) | Preference votes of 3 (skill, no skill) | Graders' suspected items (skill, no skill) | Time and turns (skill, no skill) |
|---|---|---|---|---|---|
| Camp Fire, web | 24.33, 21.33 | 4.00, 3.00 | 3, 0 | 24, 24 | 43.6 min 27 turns; 34.4 min 106 turns |
| Hartley's, notes | 24.33, 23.00 | 4.00, 3.33 | 2, 1 | 21, 23 | 40.8 min 20 turns; 13.2 min 15 turns |

What the graders saw: on the web-reported piece the skill's text was the more careful with uncertainty (two reports, two timings; 84 against 85 dead) and the fairer to the town and the company, while the no-skill text was the more ambitious and carried more specifics nobody could source; on the notes-based essay the skill's text had a real turn and kept to the record, while the no-skill text kept every stammer but altered one time, printed an inference from the off-the-record answer, and built a meaning for a gesture that no file supports. Limits: the graders are language models, as is the writer; the Camp Fire fact-check reached only part of the record (many sources refused automated access, so "not found" is not "false"); the no-skill runs were given the same brief, rules included; and no text was rated "publish as is".

## Baseline

Not yet measured for this skill; record it before comparing versions. The skill exists to change what a one-turn answer leaves out: no ledger, no locators for quotations, scenes written as if the writer had been there, no right of reply, no stated uncertainties. A run that regresses on any of them fails even when the lint passes.
