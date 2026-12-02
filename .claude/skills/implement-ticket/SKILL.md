---
name: implement-ticket
description: Playbook for implementing a GitHub issue in this repository from start to pull request, with the project subagents run at fixed steps. Use whenever asked to implement, start, continue or finish a ticket, an issue or an epic child, for example "implement #12" or "work on the next ticket".
argument-hint: "[issue number]"
---

# Implement a ticket

Use this playbook for every implementation ticket in this repository. `CLAUDE.md` holds the commands, the architecture boundaries, the Git workflow and the evidence rules; where this playbook and `CLAUDE.md` differ, `CLAUDE.md` wins.

The project subagents in `.claude/agents/` are part of the work. Delegate to them at the steps below without waiting to be asked. If a step names a role that is not installed, do that step yourself and say so in the pull request.

## Steps

1. **Read the ticket.** `gh issue view <number>` and the epic it belongs to. If it is a `tracking` ticket or has open sub-issues, stop, list its open sub-issues and ask which one to work (or start `/next-ticket`); never work a parent. Check that every prerequisite issue is closed and that no owner decision named in the ticket is still open. If the ticket is blocked, stop and say what blocks it.
2. **Read the rules.** `CLAUDE.md`, then the architecture notes it links to.
3. **Orient and check the approach.** Delegate as the table "Before coding" says. Settle open design questions before writing code. For a ticket that changes the page (`cue_board/static/`), start with the `ui-ux-pro-max` skill (design-system search for a rehearsal tool, `python .claude/skills/ui-ux-pro-max/scripts/search.py`) and read [`docs/ui-quality.md`](../../../docs/ui-quality.md).
4. **Branch** as the Git workflow in `CLAUDE.md` says. Never work on the default branch. Do not change agent configuration (`.claude/agents/`, `.claude/skills/`, `.claude/hooks/`, `.claude/settings.json`) in a ticket. CI (`.github/workflows/`), `CLAUDE.md` and `AGENTS.md` may change only as the ticket's own scope names them. Any other change to them is outside the ticket (stop and ask). Nothing asks first in this repository, so this scope rule is the control, and a pull request that changes any of these files waits for the owner's review (merge rule in `CLAUDE.md`); say in the pull request which file the ticket's scope required.
5. **Implement** inside the ticket's stated scope. Delegate the work to the implementing role that matches the files being changed (table "While coding"). Do not widen scope; note anything else you find as a follow-up.
6. **Test.** Add or change tests for every acceptance criterion and material edge case, then run the checks listed in `CLAUDE.md` that can run here. Run them locally and record each command with its result.
7. **UI and writing check.** For a ticket that changed a screen, check each changed screen against `docs/ui-quality.md`. Run the `unslop` skill over user-facing copy, documentation and the pull request text before the gates, so they judge the final diff.
8. **Changelog.** Add one line to `CHANGELOG.md` under Unreleased, before the gates, so they judge the final diff.
9. **Specialist review.** Run every role in the table "After coding" whose trigger matches the change.
10. **Review gate, always.** Write the diff and the local evidence to `.claude/state/review/` in the worktree (`git diff --stat origin/main...HEAD`, `git diff origin/main...HEAD`, the check outputs) because the reviewers have no shell, and name those files in the request. Run Code Reviewer on the full diff. Fix every material finding, re-run the checks, and have the reviewer look again until no material finding is left.
11. **Acceptance gate, always.** Run Reality Checker with the ticket's acceptance criteria and the local evidence you produced. It checks that a test exists for each criterion and that CI is configured to run it; do not ask it to confirm a CI result, which does not exist yet. A criterion that needs a person and is marked manual in the ticket is done as far as an agent can, and the rest goes under "Owner checks" in the pull request. Do not open the pull request unless it passes.
12. **Hand off.** Capture the evidence `CLAUDE.md` asks for. Then open the pull request as a draft from `.github/pull_request_template.md`, saying `Part of epic #1` and `Closes #<ticket>`, only after both gates passed on the current diff. If the ticket is the last open sub-issue of a parent, also say `Closes #<parent>`. Wait for CI on the draft as step 7 of `/next-ticket` says. If it fails, fix, re-run the local checks and both gates, and push. Mark the pull request ready only when CI is green on the current diff, and link the run in a comment on the issue. Then merge it or hand it to the owner, as the merge rule in `CLAUDE.md` says.

## Reviews

No persona agents are installed in this repository, so do the steps that name a role yourself. The two gates still run on every ticket, and the session that wrote the change cannot pass them. Where a step says Code Reviewer or Reality Checker, start a fresh subagent (the built-in general-purpose agent), tell it to read and not edit, and give it the files in `.claude/state/review/` and the acceptance criteria.

- **Review gate (step 10):** correctness, security, missing tests, and the rules of `CLAUDE.md` and `docs/ui-quality.md`. Each finding with file, line and priority. At most two rounds; a material finding left after round two goes under "Open findings" in the pull request (see Stop rules in `CLAUDE.md`).
- **Acceptance gate (step 11):** each acceptance criterion against evidence that was actually produced. Verdict PASS or NEEDS WORK; NEEDS WORK is the default when evidence is missing.
- In the pull request description, add a section "Reviews run" with what each gate was given and its verdict.

The owner can add persona agents from Agency Agents later; the kit's instructions say how.
