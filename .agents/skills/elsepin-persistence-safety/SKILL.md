---
name: elsepin-persistence-safety
description: Protect saved pin, route, widget and backup identity during Elsepin edits and async loads.
---

Use only in N3moStudio/Elsepin-QA. Follow the project's AGENTS.md and current task scope. In a read-only review, return evidence and suggestions without editing or dispatching jobs.

Read docs/DEV-MODE.md before touching persistence and docs/BACKUPS.md before changing import or export. Use synthetic data. Follow the stored ID, current edit draft, async destination and write through relaunch.
For a saved route add a stop with space and at the library limit. Verify Save changes updates the same record with the right metadata and no duplicate. Check cancel and reopen. For a pin confirm both saved and recent addresses refer to the selected coordinate. During a deferred load verify no empty snapshot overwrites saved data.
Preserve demo isolation, key names, app groups, backup compatibility, credentials and evidence of uncertain session clears. No destructive migration or reset to hide a failure.
