# Implementer map

Status: **only the scaffold exists, no product behaviour.** The modules below exist as empty stubs, except `cli.py` (help, version and stub commands) and `static/` (only `tokens.css`). This page maps the boundaries that [PROJECT-PLAN.md](PROJECT-PLAN.md) requires onto a module layout so that parallel tickets do not collide. It adds no requirement; the plan wins where they differ. The names are the orchestrator's proposal, fixed by the scaffold; a ticket that changes one corrects this page in the same pull request.

## Planned module map

| Boundary | Module | Owns | Parent ticket |
|---|---|---|---|
| Command line | `cue_board/cli.py`, `cue_board/__main__.py` | `--help`, `--version` and the `preflight`, `init` and `serve` commands | #2 |
| Contracts | `cue_board/contracts.py` | Draft, cue, snapshot, run, event and command shapes, limits and error codes | #2 |
| Storage | `cue_board/store.py` | SQLite schema, workspace initialisation from the fixture, single-writer lock, transactions | #2, #3, #5 |
| Drafts and versions | `cue_board/drafts.py` | Draft revisions, validation with row-level errors, publish and clone | #3 |
| Reducer | `cue_board/reducer.py` | Pure transition rules, frontier, blocker reasons, replay | #4 |
| Commands and recovery | `cue_board/commands.py` | Command IDs and base sequence, atomic commit, restart recovery, view check | #5 |
| HTTP | `cue_board/server.py` | Loopback bind, request guards, routes for drafts, versions, runs, commands and events, static assets | #2 (bind, guards, first page), #3, #5, #6 |
| Browser assets | `cue_board/static/` | Shared tokens, first page, operator board and read-only observer page | #2, #5, #6 |
| Fixtures | `tests/fixtures/` | Reading Night cues and the 20-event expected trace, authored by hand | #2, #4, #7 |
| Tests | `tests/` | `unittest` modules, run by `python -m unittest discover -s tests` | every ticket |

Documents that tickets also change: `CLAUDE.md` and this page (status, #2 and #7) and `docs/offline-verification.md` (evidence, #7).

Dependency direction: `cli` depends on `server` and `store`; `server` depends on `commands`, `drafts` and `store`; `commands` on `reducer` and `store`; `drafts` on `contracts` and `store`; `reducer` on `contracts` only. `contracts` imports nothing from the package. Test fixtures import nothing from the package.

## Freeze points

Parallel tickets rely on these shapes. A ticket that changes a frozen shape updates this page and every dependent ticket in the same pull request.

- **Draft, cue, run and command contracts**: ticket #2 writes them down here before #3 and #4 start in parallel.
- **Snapshot and event shapes** read by the reducer and the browser (#4; #6 may start from fixture views of the same shape).

## What is verified where

Python tests run locally and in CI on Linux and Windows. Browser checks are manual in Chrome unless a ticket states a headless run.
