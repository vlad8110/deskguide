# DeskGuide backend coverage

Measured December 02, 2026 from a clean Git archive of `d35e227a55ee5465f206b1a1dbb8e274dc8cf97e`.

| Scope | Executed lines | Executed branch outcomes | Combined coverage.py score |
| --- | ---: | ---: | ---: |
| Total | 1670/1743 (95.81%) | 478/532 (89.85%) | 94.42% |
| app/__init__.py | 139/142 (97.89%) | 31/34 (91.18%) | 96.59% |
| app/access.py | 54/54 (100.00%) | 14/14 (100.00%) | 100.00% |
| app/accounts.py | 101/121 (83.47%) | 17/26 (65.38%) | 80.27% |
| app/agent_support.py | 125/129 (96.90%) | 42/46 (91.30%) | 95.43% |
| app/auth.py | 129/132 (97.73%) | 37/40 (92.50%) | 96.51% |
| app/citation_release.py | 141/149 (94.63%) | 50/58 (86.21%) | 92.27% |
| app/clock.py | 6/6 (100.00%) | — | 100.00% |
| app/cohere_services.py | 213/224 (95.09%) | 80/88 (90.91%) | 93.91% |
| app/db.py | 97/100 (97.00%) | 27/28 (96.43%) | 96.88% |
| app/errors.py | 18/19 (94.74%) | 3/4 (75.00%) | 91.30% |
| app/feedback.py | 76/79 (96.20%) | 21/22 (95.45%) | 96.04% |
| app/inquiries.py | 181/189 (95.77%) | 71/80 (88.75%) | 93.68% |
| app/inquiry_types.py | 62/62 (100.00%) | — | 100.00% |
| app/sources.py | 40/40 (100.00%) | 10/10 (100.00%) | 100.00% |
| app/support.py | 288/297 (96.97%) | 75/82 (91.46%) | 95.78% |

Python: **434 passed in 48.06s** (Python 3.13.18, pytest 9.2.0, coverage.py 7.18.0). The full Python suite includes the Python–Node reply contract.
Node: **177 tests passed** in a separate local run (Node.js 26.13.0). This total does not measure JavaScript source coverage.

## Method

- Extracted the exact revision with `git archive` into an isolated directory. Ran the Python suite from that archive using the project's pinned development environment plus a temporary coverage.py install.
- Ran `python -m coverage run --branch --source=app -m pytest -q` with an isolated data file and pytest temporary directory. The measurement covers executable statements and branch outcomes in the Python `app` package. The combined score uses both statements and branch outcomes as opportunities.
- Application tests used isolated SQLite data, fictional identities, and simulated provider behavior. The browser reply contract used an ephemeral loopback HTTP server. No live Cohere or Render requests were made.
- Source coverage does not establish whether every assertion proves the intended outcome. The report does not cover JS, HTML, CSS or SQL source lines, real provider integration, Render runtime behavior, or performance.

## Largest remaining branch gaps, by unexecuted outcomes

- `app/accounts.py`: 9 unexecuted branch outcomes and 20 unexecuted executable lines.
- `app/inquiries.py`: 9 unexecuted branch outcomes and 8 unexecuted executable lines.
- `app/citation_release.py`: 8 unexecuted branch outcomes and 8 unexecuted executable lines.
- `app/cohere_services.py`: 8 unexecuted branch outcomes and 11 unexecuted executable lines.

The detailed terminal and JSON reports preserve exact missing lines and branches for prioritizing tests.

Concrete follow-ups include covering account CLI validation and duplicate mappings, coordinator handling of malformed retrieval and exhausted budgets between stages, rejected manifest or guide fields during pinned-release setup, and the Cohere transport's oversized-response and expired-budget paths. These are opportunities to add stronger regression evidence, with separate deployed acceptance still pending.

## December 2 repeat check

A fresh local archive of the same revision passed 434 Python tests, 177 Node tests, Ruff lint and formatting for all 85 files. The repeat check used disposable data and simulated providers. Coverage above comes from the separately instrumented run.
