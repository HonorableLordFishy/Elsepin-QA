---
name: elsepin-debugging
description: Locate the first failing operation in an Elsepin test and separate app failures from test setup.
---

Use only in N3moStudio/Elsepin-QA. Follow the project's AGENTS.md and current task scope. In a read-only review, return evidence and suggestions without editing or dispatching jobs.

Read the exact XCTest, not only the run conclusion. Compare the requested state, observed state, earliest divergence, next unexecuted checks and a nearby passing flow. Pair the event trace with one relevant control or state owner. Distinguish timeout, missing identifier, off-screen control, stale data and a provider returning no route.
State one falsifiable hypothesis and smallest test. Repair at the owning layer. Keep user actions real. A stale test may change how it finds an element only if the same user result is still asserted. Avoid longer sleeps, bypasses or converting a live failure to a fixture pass. Save the failed observation and the recheck separately.
