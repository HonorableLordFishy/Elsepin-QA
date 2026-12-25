---
name: elsepin-verification
description: Verify Elsepin QA claims against the exact run, revision, test state and reviewed screenshots.
---

Use only in N3moStudio/Elsepin-QA. Follow the project's AGENTS.md and current task scope. In a read-only review, return evidence and suggestions without editing or dispatching jobs.

Match the tested SHA and run attempt to the proposed diff. Use qa/cases.py for coverage and qa/collect.py for the machine record. Count unique methods and retain each attempt. Distinguish clean pass, retry-pass, failed, skipped, unfinished and no result. Never count a missing selector or no frames as visually passed.
Check for hidden removals, reduced assertions, skip conditions, relaxed tolerances, unreviewed pixels, wrong repository or unrelated changes. Attach run links and the first observed failure step. List remaining signed-phone tests separately. No claims of shipping, pairing success, battery savings or verified UI without evidence.
