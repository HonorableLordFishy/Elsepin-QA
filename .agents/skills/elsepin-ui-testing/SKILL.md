---
name: elsepin-ui-testing
description: Repair native XCTest interaction and capture coverage in Elsepin without weakening behavioral assertions.
---

Use only in N3moStudio/Elsepin-QA. Follow the project's AGENTS.md and current task scope. In a read-only review, return evidence and suggestions without editing or dispatching jobs.

Inspect the target in Validation/UITests and the corresponding SwiftUI accessibility tree. Reproduce the real fixture and entry point. Confirm screen, label or identifier, hittability and expected state transition before tapping. Use stable scoped identifiers, predicates and bounded expectations. Preserve the original assertion intent and timings.
For a missing control, first check changed wording, scrolling, focus, sheet and keyboard. Capture parent, action, committed or cancelled result, return and first failure. For SpringBoard tests distinguish process or accessibility loss from incorrect widget behavior. Keep gallery methods isolated. Never add app code that detects a test to fake success. Recheck only the affected flow once.
