# Elsepin QA handoff

**Initial state** · Independent snapshot from `49dc85319b5c33fefc69de608d5d8d68e4f0450d`. Historical record across multiple revisions was 208 passed, 18 failed and 2 iOS 27 cases skipped among 228 named checks. The 18 observations in `failures.csv` are a starting list, not 18 proven product bugs. The speed reset and the rapid slider sweep are different tests. Preserve the former while investigating the latter.

**Next** · Check QA Actions for an existing `qa-18` run on the same app revision. Reuse it if present. Otherwise the authorized writer dispatches once. Keep QA main as the baseline. Use `qa/fix-18` for corrections.

## Update this short record after each phase

- Writer / branch / tested SHA / run URL and attempt
- Group and exact test IDs / first outcome and retries / first failed step
- Frames inspected / score or unknown / blocked task / evidence path
- Confirmed cause or still unknown / minimal fix / files / preserved behaviors
- Recheck SHA and URL / pass, retry-pass, failure, skip or missing
- Next owner and one next action / genuine device-only gaps

Keep raw evidence local. Pass a short excerpt to the next model only if it cannot read this branch. A default-branch import can be stale.
