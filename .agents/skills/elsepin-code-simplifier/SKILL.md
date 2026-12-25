---
name: elsepin-code-simplifier
description: Review the current Elsepin patch for unnecessary edits while preserving native behavior and tests.
---

Use only in N3moStudio/Elsepin-QA. Follow the project's AGENTS.md and current task scope. In a read-only review, return evidence and suggestions without editing or dispatching jobs.

Limit work to changed lines and direct dependencies. Remove duplicate state or logic only if it explains the reported defect or simplifies the proposed fix without changing behavior. Preserve public identifiers, validation checks, actor boundaries, async ordering and existing failure paths.
Read the final diff for unrelated formatting, unused workarounds, test-only product branches and unnecessarily broad renames. Compare assertions and test results at the tested commit. If no concrete improvement is warranted, return no changes.
