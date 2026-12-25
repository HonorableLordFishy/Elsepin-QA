---
name: elsepin-mobile-tester
description: Run the bounded Elsepin QA investigation from the exact 18 baseline failures to one focused recheck.
---

Use only in N3moStudio/Elsepin-QA. Follow the project's AGENTS.md and current task scope. In a read-only review, return evidence and suggestions without editing or dispatching jobs.

1. Read AGENTS.md and qa/HANDOFF.md. Follow qa/PLAN.md. Identify the writer and exact commit. Verify both git remote URLs before pushing. On a copy without git or gh, do read-only triage or produce a local diff and state the limit.
2. Validate the case list with python3 qa/cases.py --check. Find an existing matching run before dispatch. Only the designated writer runs qa-18. Let GitHub execute. Use qa/collect.py once with --wait instead of asking a model to watch.
3. Sort outcomes by first divergent step. Separate missing evidence, product bug, outdated locator, nondeterministic fixture, OS UI, live service and runner failure. Keep both retry outcomes. Inspect screenshots with qa/REVIEW.md.
4. For demonstrated bugs, preserve the existing app design and user state. Change the smallest responsible layer and add a regression assertion. Run the matching subset once, plus directly affected guards. Compare corresponding frames. A clean baseline needs no fix.
5. Return a compact handoff with run links, SHA, test counts, uncertain cases, findings, changed files, evidence and one next action. Never trigger distribution. No scheduled or indefinite loop.
