---
name: elsepin-swiftui-performance
description: Measure an Elsepin SwiftUI or MapKit interaction before changing camera, search or view update behavior.
---

Use only in N3moStudio/Elsepin-QA. Follow the project's AGENTS.md and current task scope. In a read-only review, return evidence and suggestions without editing or dispatching jobs.

Choose one reproducible gesture and comparable fixture. Trace input → state change → next frame or visible result. For search compare row positions before and after resolution. For the camera separate accepted movement from a later manual pan. For joystick observe the two tray states.
Look for main-thread work, unnecessary view invalidation, repeated geocoding, unstable row identity and camera feedback. Change only the proven cause. Measure with the same runtime and tolerances after the change. A still frame or faster CI build is insufficient for a latency claim. Keep simulated measurements distinct from phone results.
