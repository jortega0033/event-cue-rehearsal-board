# Owner decisions

A dated record of the decisions made for this repository, so the rules do not depend on anyone's memory of a conversation. Changing any entry needs the owner. An agent that finds a decision blocking a ticket stops and says so.

The owner made decisions 1 to 10 and 12 for all repositories that get the SDLC kit (on 2026-11-22; 4, 5 and 9 changed on 2026-11-27), and asked on 2026-12-02 to apply the kit here (jortega0033/sdlc-kit v1.4.0). Each row says who decided.

| # | Decision | Source | Date | Implemented in |
|---|---|---|---|---|
| 1 | The instructions, tooling and playbook live on the default branch (`main`). | decided by the owner | 2026-11-22 | `CLAUDE.md`, `.claude/`, `.github/` |
| 2 | No persona agents are installed; the owner can add them from Agency Agents. The review and acceptance gates run as fresh subagents. | decided by the owner | 2026-11-22 | `.claude/skills/implement-ticket/SKILL.md` "Reviews" |
| 3 | Every open ticket is about app implementation; tooling is installed, not ticketed. | decided by the owner | 2026-11-22 | `.claude/`, `.github/`, `docs/` |
| 4 | Agents take tickets to a pull request and merge the small, low-risk ones themselves; anything critical (business, cost, security, dependencies, CI, agent configuration, hard decisions) waits for the owner's review. Only the owner releases. | decided by the owner | 2026-11-27 | `CLAUDE.md` "Merge rule", `.claude/skills/next-ticket/SKILL.md`, `docs/RELEASING.md` |
| 5 | No scheduler. Ticket work starts only on the owner's go signal (`/next-ticket`), because the repository is used to train AI models. Once started, a run goes on ticket after ticket without stopping. | decided by the owner | 2026-11-27 | `.claude/skills/next-ticket/SKILL.md` |
| 6 | No review gate hook is installed, because it checks the persona gate roles. The playbook still requires both gates. | decided by the owner | 2026-11-22 | `.claude/skills/implement-ticket/SKILL.md` |
| 7 | Loop Engineering is not installed; the owner can add it at L1. | decided by the owner | 2026-11-22 | - |
| 8 | Continuous integration runs on Linux and Windows; the default branch requires a pull request and green checks. | decided by the owner | 2026-11-22 | `.github/workflows/ci.yml`; branch protection is a repository setting |
| 9 | Permission rules: documented commands and merges are allowed, and nothing asks first, so a started run is not interrupted. Denied: force pushes, pushes to the default branch, merges with `--admin`, `git reset --hard`, `git clean`, deleting the repository, releases and reads of secrets. | decided by the owner | 2026-11-27 | `.claude/settings.json` |
| 10 | Open decisions on tickets are settled with the ticket's stated default; where a ticket states none, the conservative option is taken and flagged in the issue. | decided by the owner | 2026-11-22 | The list below; the issues themselves |
| 11 | Nothing is installed on the owner's PC for this project: Python is already there. No third-party Python package is used, in the application or in tests. | recommended by the orchestrator, following the plan ("Python 3 standard library HTTP and SQLite") | 2026-12-02 | `CLAUDE.md` "Commands", `.github/workflows/ci.yml` |
| 12 | The ten UI rules in `docs/ui-quality.md` are binding, and the `ui-ux-pro-max` and `unslop` skills are installed in the repository and used for UI work and for copy. | decided by the owner | 2026-11-22 | `docs/ui-quality.md`, `.claude/skills/` |
| 13 | Visual system: the Pipenzo Flow look tokens. | decided by the owner | 2026-11-23 | `cue_board/static/tokens.css`, `docs/design-tokens.md` |
| 14 | Token rules 14-D1 to 14-D4. | 14-D1 use of yellow decided by the owner; how it is drawn, and 14-D2 to 14-D4, recommended by the orchestrator and adopted under the owner's delegation of 2026-11-23 | 2026-11-23 | `docs/design-tokens.md`; applied in UI tickets |

## Open ticket decisions settled by default (entry 10)

The plan leaves these open. Each is a recommendation by the orchestrator, adopted under entry 10 on 2026-12-02, and holds unless the owner changes it in the issue. None blocks a ticket.

| Issue | Decision | Default |
|---|---|---|
| all | Python versions | 3.12 and 3.13 in CI; the code uses nothing newer than 3.12. The plan says only "Python 3". |
| all | Package name and commands | Package `cue_board`; commands `init`, `preflight` and `serve`. The plan names the actions, not the command names. |
| #2 | Address and data directory | `http://127.0.0.1:8768`, changed with `--port`; `--data-dir` is required and has no default, as the plan asks for a dedicated directory. |
| #2 | Platforms | Linux is the plan's target (exclusive Linux file lock). Code and tests also run on Windows; the lock uses `fcntl` or `msvcrt`. |
| #2 | Preflight output | `preflight` reports the Python version, the SQLite version and whether a Chrome executable is found; a missing Chrome is a warning, not a test failure. |
| #3 | Draft revision | An integer counter per rundown; a save carries the revision it was read at and a mismatch is a stale-edit error. |
| #3 | Version selection | A new run uses the version the caller picks, defaulting to the latest published one; the plan says "explicitly selected". |
| #5 | Command ID and base sequence | The browser generates the ID; the server never invents one. The base is the sequence of the view the caller last read. |
| #6 | Observer refresh | Poll every 2 seconds with read requests; the plan gives no interval. |
| #6 | Event history size | The operator board shows the last 10 events; the events route pages at the plan's 100. |
| #7 | Network block in Chrome | Recorded as an owner check with the steps, or a headless run with a blocking host rule; the pull request says which. |
| none | Licence | MIT, already in the repository (`LICENSE`). No ticket changes it. |
