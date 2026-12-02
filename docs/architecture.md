# Implementer map

Status: **only the scaffold exists, no product behaviour.** The modules below exist as empty stubs. This page maps the boundaries that [PROJECT-PLAN.md](PROJECT-PLAN.md) requires onto a module layout so that parallel tickets do not collide. It adds no requirement; the plan wins where they differ. The names are the orchestrator's proposal, fixed by the scaffold; a ticket that changes one corrects this page in the same pull request.

## Planned module map

| Boundary | Module | Owns | Parent ticket |
|---|---|---|---|
| Contracts | `cue_board/contracts.py` | Draft, cue, snapshot, run, event and command shapes, limits and error codes | #2 |
| Storage | `cue_board/store.py` | SQLite schema, workspace initialisation from the fixture, single-writer lock, transactions | #2, #5 |
| Drafts and versions | `cue_board/drafts.py` | Draft revisions, validation with row-level errors, publish and clone | #3 |
| Reducer | `cue_board/reducer.py` | Pure transition rules, frontier, blocker reasons, replay | #4 |
| Commands and recovery | `cue_board/commands.py` | Command IDs and base sequence, atomic commit, restart recovery, view check | #5 |
| HTTP | `cue_board/server.py` | Loopback bind, request guards, routes for drafts, versions, runs, commands and events, static assets | #2 (guards), #3, #5, #6 |
| Browser assets | `cue_board/static/` | Operator board and read-only observer page | #6 |
| Fixtures | `tests/fixtures/` | Reading Night cues and the 20-event expected trace, authored by hand | #2, #4, #7 |

Dependency direction: `server` depends on `commands`, `drafts` and `store`; `commands` on `reducer` and `store`; `drafts` on `contracts` and `store`; `reducer` on `contracts` only. `contracts` imports nothing from the package. Test fixtures import nothing from the package.

## Freeze points

Parallel tickets rely on these shapes. A ticket that changes a frozen shape updates this page and every dependent ticket in the same pull request.

- **Draft, cue, run and command contracts**: ticket #2 writes them down here before #3 and #4 start in parallel.
- **Snapshot and event shapes** read by the reducer and the browser (#4; #6 may start from fixture views of the same shape).

## What is verified where

Python tests run locally and in CI on Linux and Windows. Browser checks are manual in Chrome unless a ticket states a headless run.
