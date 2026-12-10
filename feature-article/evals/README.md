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

## Baseline

Not yet measured for this skill; record it before comparing versions. The skill exists to change what a one-turn answer leaves out: no ledger, no locators for quotations, scenes written as if the writer had been there, no right of reply, no stated uncertainties. A run that regresses on any of them fails even when the lint passes.
