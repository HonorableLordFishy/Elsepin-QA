# Copy one prompt for your role

Open **N3moStudio/Elsepin-QA** in a new project. In GitHub's access picker grant only this repository where supported. Use your existing GitHub sign-in. Never paste a personal token, phone credentials, device ID or private screenshots into chat. Prefer a real local clone for the writer. [Freebuff GitHub setup](https://freebuff.com/docs/github) · [FreeCode import](https://freecode.sh/docs/github-import) · [Skills](SKILLS.md)

## 1 · Freebuff Code on Desktop as the only writer

```text
/elsepin-mobile-tester
Work only in N3moStudio/Elsepin-QA on qa/fix-18. Read AGENTS.md, qa/HANDOFF.md and qa/PLAN.md. You own the bounded QA pass. This chat is for diagnosis and fixes, with no new product features, redesign or second planning process. Verify both origin URLs. Reuse an existing matching run or dispatch qa-18 once. Let qa/collect.py wait, then review the 18 exact cases, all attempts and actual screenshots with qa/REVIEW.md. Classify product, test, fixture, live-service and runner issues separately. Fix only proven defects in one batch, preserve approved UI and all behavioral assertions, and add targeted regression coverage. Push only the work branch. Recheck affected cases and directly related speed, camera, GPX or backup guards once. Record tested SHAs, links, counts, screenshots inspected, unknowns and one next action in qa/HANDOFF.md. Stop after that. No main pushes, original repo changes, merges, publishing, paid services or permission changes. If GitHub or image access is missing, continue local work and state what you could not verify. Do not invent results.
```

If the slash menu is missing, replace the first line with “Read .agents/skills/elsepin-mobile-tester/SKILL.md”. Use the same approach with the other skills.

## 2 · FreeCode with Gemini Helium for independent review

```text
$elsepin-screen-review
Read AGENTS.md and qa/REVIEW.md. Review only the supplied run's screenshot sequences and matching diff for N3moStudio/Elsepin-QA. State the SHA and whether it matches the evidence. No writes, workflow dispatches or redesigns. For each changed task predict the next tap, inspect the actual outcome, cancellation and return, then grade the five criteria. Give frame names, exact blockers and unverified steps. Never infer tap behavior or timing from stills. If a frame is missing or unreadable, say so. Return only actionable findings and a compact handoff to the writer.
```

Use the local QA folder and the matching run's `.build/qa` directory. If using the web copy, supply only the sanitized evidence and relevant diff. A browser import copies the default branch and does not track later branch changes or push them back. Check the SHA first.

## 3 · FreeCode with DeepSeek or Muse for a narrow diagnosis

```text
$elsepin-debugging
Read only the assigned failing row of qa/failures.csv, its exact test method, the matching run excerpt and directly related source. Treat the historical observation as a hypothesis. Identify the earliest divergent event, the owning layer and one falsifiable explanation. Return a minimal proposed diff and one regression assertion in under 250 words plus code. No repository writes, fresh jobs, weaker expectations or UI changes. If the evidence is incomplete say which single observation would resolve it.
```

Assign DeepSeek one failure cluster such as saved-route identity. Use Muse to challenge the proposed patch for a different failure mode or vice versa. Avoid both reading the same logs unless the first diagnosis is disputed.

## 4 · Handoff if a limit interrupts work

```text
Read AGENTS.md and the latest qa/HANDOFF.md from the verified work branch. Resume only the next incomplete step. Check git status, SHA and existing run IDs before acting. Do not start a second baseline. If another tool is the writer, stay read-only. Return a short handoff with the files, finding, proof, uncertainty and single next step.
```

## 5 · New feature in a separate chat

```text
This is a separate product request for planning only. Use the approved Elsepin design guide and the relevant existing SwiftUI component. Keep the current QA branch untouched. I want [specific behavior] at [screen path]. Explain the user benefit, current behavior, smallest change, tradeoff and acceptance test. Identify conflicts with chosen decisions. No code changes or CI until the specific scope and a separate feature branch have been authorized.
```

## Use each allowance deliberately

- [Freebuff](https://freebuff.com/docs/models) has its own pool when using its included models. Keep the writer there while it has capacity. Using a connected Codex or paid API provider can consume that provider's allowance. An effort setting is not a promise of unlimited tokens.
- [FreeCode Usage](https://freecode.sh/docs/usage-limits) or `/usage` shows the actual reset timers. DeepSeek 4.1 Flash and Muse Ember share the daily pool shown in the supplied usage screen. Switching between them does not double it. Start the daily pool for small independent jobs, then spend the separate Gemini Helium promo on a complex review. Current docs describe 24-hour and seven-day windows respectively, each starting on first use. Check current balances as offers change.
- FreeCode cloud time is separate from model usage. The current limit is eight hours per account per day. Local Desktop projects avoid that cloud timer. GitHub Actions can continue after closing an editor. Never keep a model refreshing a run or send raw logs when a short summary and the first error will do.
- Keep skills available for mixed use. Use a fresh chat for feature work so brainstorming and design guidance do not accidentally expand a QA fix. No need to delete or globally disable skills.
