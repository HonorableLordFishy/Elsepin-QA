---
name: elsepin-screen-review
description: Grade Elsepin simulator frames in sequence and flag usability regressions without redesigning screens.
---

Use only in N3moStudio/Elsepin-QA. Follow the project's AGENTS.md and current task scope. In a read-only review, return evidence and suggestions without editing or dispatching jobs.

Read qa/REVIEW.md. Load only the affected design section from docs/ELSEPIN-STYLE.md and the nearest working native control. Verify which captures are sketches and which come from the tested SHA.
1. Begin with the real previous screen. Predict the next tap before seeing the next frame. Log the result and what Back, Cancel, save and re-open do. Read failed and retried frames too.
2. Use the five rubric scores with ? for unknown. Record frame names, first misleading action and task impact. Use interaction traces for timing, full-row taps and persistence. A screenshot cannot prove them. No image access means visual review is unverified.
3. Report only proven defects or an absent piece of evidence. Check one matched recheck. Never substitute generated screens or an attractive mockup for XCTest evidence.
