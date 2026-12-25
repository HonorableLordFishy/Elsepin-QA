---
name: elsepin-swiftui-view-refactor
description: Make a minimal Elsepin SwiftUI structural fix without losing identity, gesture state or layout.
---

Use only in N3moStudio/Elsepin-QA. Follow the project's AGENTS.md and current task scope. In a read-only review, return evidence and suggestions without editing or dispatching jobs.

Use only when an identified bug requires a view structure change. Read the existing view and the nearest successful component first. Trace ownership of bindings, observable state, presentation, focus, navigation and task cancellation. Preserve stable identity and accessibility labels.
Extract only the smallest necessary portion. Keep environment styling, existing button roles, hit-testing, detents, safe areas and native back gesture. Compare matched before and after navigation, cancellation, keyboard and reopening. No unrelated cleanup or view rewrite.
