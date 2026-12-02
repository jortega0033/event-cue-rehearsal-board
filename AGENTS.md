# AGENTS.md

The full repository instructions are in [CLAUDE.md](CLAUDE.md). This file repeats only what an agent needs before it reads that.

## Status

Only the scaffold exists, with no product behaviour. The repository holds the plan (`docs/PROJECT-PLAN.md`), the delivery tooling, a runnable package skeleton and the backlog (epic #1). Python is installed on the owner's PC, so every command runs locally and in CI; record both.

## Commands (tests, help and version are real (scaffold); the rest are planned stubs)

```
python -m unittest discover -s tests
python -m cue_board --help
python -m cue_board preflight
python -m cue_board init --data-dir ./data
python -m cue_board serve --port 8768 --data-dir ./data
```

Python standard library only. Do not add a package, a download or a CDN reference. The server binds `127.0.0.1` only.

## Ticket work

To implement a GitHub issue, follow the steps in [.claude/skills/implement-ticket/SKILL.md](.claude/skills/implement-ticket/SKILL.md). No persona agents are installed: the review gate and the acceptance gate run as fresh subagents, because the agent that wrote the change cannot pass them. An agent that cannot start a subagent does not push or open the pull request: it stops and reports that the gates could not run. The order is: local evidence, both gates, draft pull request, CI, ready on green CI, then merge or hand over as the merge rule in `CLAUDE.md` says.
