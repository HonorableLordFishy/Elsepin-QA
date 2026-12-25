---
name: elsepin-route-speed
description: Verify Elsepin path versus movement, mapped-limit restoration, per-leg speeds, and fast slider changes.
---

Use only in N3moStudio/Elsepin-QA. Follow the project's AGENTS.md and current task scope. In a read-only review, return evidence and suggestions without editing or dispatching jobs.

Trace Plan a route → leg movement → route path and the active trip's ⋯ → Mode & speed separately. Keep route geometry distinct from movement and pace. Check Keep path, explicitly requested New directions, cancel, reopening and the correct leg scope.
Compare the driving target, mapped cap, per-gap override, estimate and actual current speed. Preserve user overrides when limits are switched off and back on. Never present a guess as a posted limit. Preserve active route state and existing provider fallback labeling.
Read qa/cases.py and the precise XCTest. The quick sweep must publish intermediate values in both directions and a final end. Reset is a separate control. Check the final committed speed after dismissal. Use traces and before/after screens. Preserve tolerances and never fabricate live cycling steps.
