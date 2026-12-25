# Elsepin skill pack

The reviewed repository preserved the [original skill inventory](../docs/SKILL-PROVENANCE.md), [design decisions](../docs/ELSEPIN-STYLE.md), [native review method](../docs/SCREEN-REVIEW.md) and [visual references](../docs/design). It excluded the old workstation skill files. The 10 corresponding skills below are **new project-specific reconstructions**, plus three new skills. All 13 are short Markdown files. They install no hooks, MCP servers or executable dependencies. Each has a distinct Elsepin name so general tools can stay installed.

## Install once

- **Freebuff Desktop** · Open the existing N3moStudio/Elsepin-QA clone in Code mode. Type `/elsepin-mobile-tester`. If project skills are unavailable, use Settings → Skills → Upload and select the individual `SKILL.md` in each desired folder. Start with mobile-tester, screen-review and route-speed. Avoid duplicate global copies. [Freebuff skills](https://freebuff.com/docs/skills)
- **FreeCode** · Open the same repository folder, or import the QA repo in a new project. Type `$elsepin-` in chat. FreeCode reads the root `AGENTS.md` and `.agents/skills/<name>/SKILL.md`. Its “On this computer” scan lists available imports. No Codex imports are needed. Importing a local Xcode command does not install a Mac simulator on Windows. [FreeCode skills](https://freecode.sh/docs/project-instructions)
- If the selector is missing, open the corresponding file by path and ask the agent to follow it for this task. Use a fresh chat after a sync. Confirm it can state the allowed repo, branch and stopping rule before edits.

| File | Original role | Use |
| --- | --- | --- |
| [elsepin-mobile-tester](../.agents/skills/elsepin-mobile-tester/SKILL.md) | elsepin-mobile-tester | Run the bounded Elsepin QA investigation from the exact 18 baseline failures to one focused recheck. |
| [elsepin-screen-review](../.agents/skills/elsepin-screen-review/SKILL.md) | New | Grade Elsepin simulator frames in sequence and flag usability regressions without redesigning screens. |
| [elsepin-design-guard](../.agents/skills/elsepin-design-guard/SKILL.md) | New | Check an Elsepin SwiftUI diff against the approved hierarchy, compact sizes, themes and navigation. |
| [elsepin-route-speed](../.agents/skills/elsepin-route-speed/SKILL.md) | New | Verify Elsepin path versus movement, mapped-limit restoration, per-leg speeds, and fast slider changes. |
| [elsepin-debugging](../.agents/skills/elsepin-debugging/SKILL.md) | systematic-debugging | Locate the first failing operation in an Elsepin test and separate app failures from test setup. |
| [elsepin-verification](../.agents/skills/elsepin-verification/SKILL.md) | verification-before-completion | Verify Elsepin QA claims against the exact run, revision, test state and reviewed screenshots. |
| [elsepin-ui-testing](../.agents/skills/elsepin-ui-testing/SKILL.md) | axiom-ui-testing | Repair native XCTest interaction and capture coverage in Elsepin without weakening behavioral assertions. |
| [elsepin-persistence-safety](../.agents/skills/elsepin-persistence-safety/SKILL.md) | axiom-persistence-safety | Protect saved pin, route, widget and backup identity during Elsepin edits and async loads. |
| [elsepin-swift-concurrency](../.agents/skills/elsepin-swift-concurrency/SKILL.md) | swift-concurrency-expert | Trace stale Swift tasks and out-of-order results in Elsepin search, map, session and slider flows. |
| [elsepin-swiftui-performance](../.agents/skills/elsepin-swiftui-performance/SKILL.md) | swiftui-performance-audit | Measure an Elsepin SwiftUI or MapKit interaction before changing camera, search or view update behavior. |
| [elsepin-energy-profiling](../.agents/skills/elsepin-energy-profiling/SKILL.md) | axiom-energy-profiling | Plan a bounded Elsepin energy check when a measured power regression is in scope. |
| [elsepin-swiftui-view-refactor](../.agents/skills/elsepin-swiftui-view-refactor/SKILL.md) | swiftui-view-refactor | Make a minimal Elsepin SwiftUI structural fix without losing identity, gesture state or layout. |
| [elsepin-code-simplifier](../.agents/skills/elsepin-code-simplifier/SKILL.md) | code-simplifier | Review the current Elsepin patch for unnecessary edits while preserving native behavior and tests. |

## Avoid competing instructions

Keep current skills enabled for mixed feature and QA work. Use a separate feature chat. If a general skill actually interferes with QA, temporarily disable just that skill. Possible overlaps include `brainstorming`, `writing-plans`, `executing-plans`, `planning-with-files` and `frontend-design`. These can start another planning process or encourage a redesign. Save changes and restore them later if other projects rely on them. Leave general debugging, verification, code review and Actions help available. Invoke the project skill for this task once. Skip web, React, browser, template and generic design tools during native validation. No new provider key or Codex sign-in is needed.
