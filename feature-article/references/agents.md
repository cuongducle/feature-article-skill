# Running under other agents and models

The skill is written for any coding agent that can read files, write files, run a shell command and load a skill file (Agent Skills specification). Nothing in it names an agent or a model. The scripts need Python 3.9+ and nothing else (`python3 --version`; no packages to install).

## Tool needs

| Need | Typical tool names | If the agent lacks it |
|---|---|---|
| Web search | `web_search`, `WebSearch`, `google_web_search`, a search MCP tool | the caller supplies a research pack (documents, notes, transcripts) in `research/inbox/`; the session sets `reporting: notes` and builds the ledger from it, with `type: provided` |
| Read a page | `WebFetch`, `fetch`, a reader MCP tool | the caller saves pages as text into `research/inbox/`; same as above |
| Write and edit files | `write`, `edit`, `apply_patch`, `str_replace_editor` | any file tool works; keep the formats |
| Run the lint | `bash`, `shell`, `run_command` with Python 3.9+ | the caller runs the lint and pastes `audit/report.txt` back into the session |

## Models with small context windows or weak instruction following

- Read at most 2 pages a turn and write their rows in the same turn.
- Write the piece one section per edit, not three.
- Keep the plan lean: the frontmatter plus metadata lines only, no prose.
- Trust the lint over prose: every rule the lint checks is written into the files; every rule it cannot check is listed in `SKILL.md`.
- For a model that over-writes: the budget is 30 tool calls and about 20 turns; stop at done-when, not at exhaustion, and stop for good after the handoff.
- For a model that under-reports: the done-when list in `references/workflow.md` is the minimum; the lint's `--plan` refuses a plan whose fact, quote and detail ids are not in the files.
- For any model: the first-person guard of the lint is the backstop for the one error a model makes that a human writer cannot, describing a room it never entered.

## Non-interactive runs

The skill expects a non-interactive session started in an empty project directory with `TASK.md` as the prompt (fill `assets/TASK.template.md`). The caller cannot answer questions during the run, so the task file carries the intake answers and the session records any remaining assumption in `brief.md`. In an interactive session the intake asks at most 3 questions, each with a default.
