# Unit 8 — David Warren's verification evidence and release handoff

**Prepared:** December 2, 2026  
**Role:** Solutions Engineer, Team 4  
**Disposition:** **Scoped source/CI and historical-alpha evidence ACCEPTED; final deployed-release acceptance PENDING.**  
**Privacy:** All cited test identities and documentation examples are fictional. Do not publish provider credentials, real customer content, raw environment files, or an unreviewed full capture.

## Evidence inspected and what it supports

| Area | Evidence reviewed | Supported result | Scope / limitation |
| --- | --- | --- | --- |
| Selected code revision | PR #39 [head `f87245c64e7bc3102871aad2d83a715ec4e9cbbf`](https://github.com/vlad8110/deskguide/pull/39) and merge [`d35e227a55ee5465f206b1a1dbb8e274dc8cf97e`](https://github.com/vlad8110/deskguide/commit/d35e227a55ee5465f206b1a1dbb8e274dc8cf97e) | Customer request-list loading status uses neutral informational tone; delayed-list regression added | Code and peer-reviewed merged change, **not** proof current Render runs this SHA |
| Automated checks | [Exact-head GitHub Actions run 46566676125](https://github.com/vlad8110/deskguide/actions/runs/46566676125), reviewed jobs/logs | **5 reply-contract checks, 429 Python tests, 177 simulated Node browser-response tests passed; 0 failures.** Ruff lint/format passed | Simulated and local-style automated checks; not a measured public-worker or capacity test |
| Formal review | [PR #38 findings](https://github.com/vlad8110/deskguide/pull/38) and [PR #39](https://github.com/vlad8110/deskguide/pull/39) | Reviewer found the list-loading progress status incorrectly styled as an error; submitted corrective PR; Vlad and Hanlin approved exact head, and it merged | Fix is closed **in source control** |
| Alpha release provenance | Dated Nov 20 acceptance packet, **ZIP SHA-256 `297b8748395ad77a6121f0866fa5d70ca67114b4bcd4dcf0f30941fed693a8bc`**; packet checksum manifest covers all 9 files; pinned [alpha `c34f414b2d235e32b50cdb094cd702fc7c1f8d6d`](https://github.com/vlad8110/deskguide/commit/c34f414b2d235e32b50cdb094cd702fc7c1f8d6d) | Packet manifest and source pins reconcile with the alpha's three guide versions: DOC-001/v1, DOC-002/v1, DOC-003/v3 | Hash agreement verifies packaged copies, not independent observation time or a later release |
| Alpha AI diagnostic | `method/render_acceptance.py` and `results/render-ai-results.json` in operator packet | Operator recorded 1 real Cohere diagnostic call for supported Campus VPN answer, 0 diagnostic calls for unsupported printer question, and opened DOC-003/s2/v3 citation | Diagnostic instrumented an **isolated Flask process**. Public Gunicorn worker call count was **not** instrumented. These are reviewed **operator reports**, not my rerun or a private-account audit |
| Customer/agent workflow | `results/workflow-results.json` plus 3 packet screenshots | Operator recorded fictional support request `e1559299` through resolved v6. Screenshots directly show agent-side assigned v2, waiting_for_customer v4, resolved v6 | Customer-side API payload, absence of agent-only notes from raw JSON, role denials, intermediate customer transitions and consent appear primarily in operator result JSON, not my network capture |

The Nov 20 alpha report and the Dec 1 main-branch merged UI correction are **different revisions**. Do not convert historical alpha observations into assertions about the current final deployment without confirming the deployed code, configuration and changed behaviors.

## Final-release acceptance matrix (still open)

| Requirement / risk | Evidence needed for final check | Owner / handoff |
| --- | --- | --- |
| Actual selected release | Deploy SHA, non-secret configuration, active guide/source pins, model version, chosen final artifact | Vlad — deployment/package |
| Clean installation | One independent install from documented grader instructions, commands, seeded fictional accounts, successful smoke results | Vlad + peer observer |
| End-to-end workflows | Supported question/citation, unsupported question fallback, customer consent/save/readback, separate agent claim/reply/resolve, **customer raw API response hiding internal notes** | Vlad + David review |
| Authorization and failure cases | Distinct customer cross-access denial; agent/second-agent/administrator restrictions; source revoked or changed; malformed inputs; confirmed vs uncertain writes, replay and concurrency | David with team |
| Real Cohere privacy | Actual account/tier terms and controls; safe outbound payload with synthetic sensitive question; training, logging, retention and quotas verified; user disclosure distinct from human-support consent | Vlad / Collins / David review |
| Hosted lifecycle | Active expiration cleanup, error/log handling, backup and restoration/recovery demonstration | Vlad + peer observer |
| Bounded performance | Test configuration and generated load, response/error distributions and resource limits; disclose untested capacity | Team |
| Presentation and submission | Unit 8 Drive screenshots and 6 recordings; final script and 10–15-minute edited video; reviewed README/manual, team approval, individual PDF and actual LEO receipts | Vlad / team / David individual |

**Important:** The design's 10,000-concurrent-session goal is **not** a measured load-test pass.

## Team 4 contribution and peer-review summary

- David authored/finalized the scoped verification reviews and documented accepted versus outstanding evidence in [Issue #14](https://github.com/vlad8110/deskguide/issues/14), with privacy and testing limitations tracked in [Issues #8](https://github.com/vlad8110/deskguide/issues/8) and [#6](https://github.com/vlad8110/deskguide/issues/6).
- David submitted the formal PR #38 review finding and fixed the missed loading-state call in PR #39, including a browser-response regression; Vlad and Hanlin approved the fix before merge.
- The Nov 20 alpha packet originated with Vlad. David reviewed the supplied package and accepted **historical operator evidence**, without claiming authorship of those executed tests.
- Vlad's announced Unit 8 responsibilities include assembling video/script, final Render demonstration, documentation and deployment; David's announced responsibilities include final test evidence review, voiceover from the final supplied script, and his own individual position paper.

## Release / portfolio statement suitable for an honest final report

> DeskGuide has a tested educational prototype with documented automated regression checks and scoped operator-observed alpha demonstrations. A peer-reviewed UI defect found during final review was corrected through PR #39. The team has not yet furnished independent evidence here that the final Render deployment runs the selected revision, that all privacy/authorization/cleanup controls have passed on that deployment, or that the system sustains the design's 10,000-session target. Those claims must remain limitations or be supported by additional measured final-release evidence.

**Do not close Issues #6, #8 or #14 solely on this memo.** Update their individual acceptance criteria only after the appropriate reviewer has inspected the missing final evidence.

---
Sources: [PR #39](https://github.com/vlad8110/deskguide/pull/39); [run 46566676125](https://github.com/vlad8110/deskguide/actions/runs/46566676125); [Issue #14 scoped alpha acceptance](https://github.com/vlad8110/deskguide/issues/14#issuecomment-7264871064); Nov 20 packet provided privately for reviewer examination (not published in repository).
