---
name: elsepin-swift-concurrency
description: Trace stale Swift tasks and out-of-order results in Elsepin search, map, session and slider flows.
---

Use only in N3moStudio/Elsepin-QA. Follow the project's AGENTS.md and current task scope. In a read-only review, return evidence and suggestions without editing or dispatching jobs.

Identify the state owner, actor, task lifetime and each suspension point. Record a small sequence with request IDs and UI revisions using synthetic data. Check cancellation, superseded selections and dismissal before a late result commits. Compare accepted session data with the current user gesture.
Keep UI mutations on the owning actor. Preserve ordering of acknowledgements and the slider's terminal event. Avoid blanket detached tasks, disabling isolation checks or moving networking onto the UI thread. Test an older response completing after a new intent plus the ordinary success path. No sensitive payloads in traces.
