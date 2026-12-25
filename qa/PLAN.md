# Bounded native QA run

Use the [handoff](HANDOFF.md), [case list with original run links](failures.csv) and [review rubric](REVIEW.md). Only the designated writer dispatches GitHub jobs. The default focus runs exactly the 18 named historical UI tests across four isolated jobs. The workflow also runs its existing supporting tests. It is a reproduction on one shared source revision. The old results came from several commits and runner conditions, so failures may change.

## Start from the QA clone

Use Git, Python 3.11+ and GitHub CLI signed into the account with access to this QA repo. On Windows use `py -3` instead of `python3` if needed. No Mac or signing certificate is needed locally. GitHub Actions must be enabled. Use standard hosted runners only. Start with an existing clone or `gh repo clone N3moStudio/Elsepin-QA`. From the QA folder run the checks below.

```sh
git status --short --branch
git remote get-url --all origin
git remote get-url --push --all origin
gh repo view N3moStudio/Elsepin-QA --json nameWithOwner,isPrivate,viewerPermission
git fetch origin
git branch -a
gh run list -R N3moStudio/Elsepin-QA --workflow validate-native.yml --limit 10 --json databaseId,headSha,headBranch,displayTitle,status,conclusion
```

Both URLs must point only to N3moStudio/Elsepin-QA. Stop writes for unexpected remotes, a dirty tree from someone else or the wrong project. Use the existing `qa/fix-18` branch if present and check its progress first. Otherwise create it from QA main with `git switch -c qa/fix-18 origin/main` then `git push -u origin qa/fix-18`. Never push main. No access to Actions means return the exact blocked command and continue local checks.

```sh
python3 qa/cases.py --check
python3 -m unittest discover -s qa -v
python3 -m unittest discover -s scripts/tests -v
python3 scripts/check_app_identity.py
python3 scripts/check_appearance.py
python3 scripts/package_helpers.py --check
python3 scripts/check_source_layout.py
git rev-parse HEAD
```

## One baseline

Reuse a matching run on the same revision if one exists. Otherwise dispatch once and record the run ID after matching the SHA and title. In the [web UI](https://github.com/N3moStudio/Elsepin-QA/actions/workflows/validate-native.yml) select Run workflow → qa/fix-18 → qa-18. Leave ui_test blank and validate_device off. The equivalent CLI commands follow. Substitute the actual number for RUN_ID.

```sh
gh workflow run validate-native.yml -R N3moStudio/Elsepin-QA --ref qa/fix-18 -f ui_focus=qa-18
gh run list -R N3moStudio/Elsepin-QA --workflow validate-native.yml --branch qa/fix-18 --limit 5
python3 qa/collect.py RUN_ID --wait
```

The collector quietly waits up to four hours, downloads native evidence and writes `.build/qa/RUN_ID-ATTEMPT/summary.csv` and local `review.html` files. Nonzero means check the run, including any retry-pass. Recover a dropped connection by reusing the same run ID. Missing artifact or incomplete method means unverified. Read the job logs if the build failed before any test. Keep raw artifacts local. GitHub artifact retention here is seven days.

| Group | Methods | What to inspect |
| --- | ---: | --- |
| qa-core | 15 | 13 main app flows and two Session Safety tests. Live cycling explicitly requests the original public Apple Maps examples. |
| qa-saved-widget | 1 | SpringBoard gallery, Add and installed saved widget. |
| qa-custom-widget | 1 | Separate SpringBoard session for a custom widget. |
| qa-pan | 1 | Pause → jump pending → new pan → release → camera retains newer intent. |
| qa-guardrails | 6 extra | Previously working speed reset, limits, stretch edits, camera fit, GPX and settings backup. Separate from the 18. |

## Investigate in this order

1. **Records** · Saved-route editing at both library sizes, deferred load and pin addresses. Read the relevant methods under `Validation/UITests`, `docs/DEV-MODE.md` and the affected stores. Compare ID, count, address and metadata before save and after relaunch. If a Settings locator fails first, later persistence checks are unknown.
2. **Control access** · Compact save pin keyboard, suggestion position, Where to size, Minimal Map, panel order and the two Session Safety cases. Check the actual visible text, scoped identifier, hit area, scroll position and current focus. Keep the two-point movement threshold. Avoid restoring old UI to satisfy stale labels.
3. **Motion** · Moving marker, diagonal joystick, quick speed sweep and new pan. Compare event order to camera revisions, gesture ownership and the last accepted update. Preserve both directions, final end event and user pan. Slider reset already passed separately.
4. **Environment** · Preserve the two gallery tests and the live cycling check. An accessibility disconnect, provider fallback or missing runtime cannot establish an app defect. Check the app's response independently. Never turn a walking fallback into a claimed cycling success.

## One corrective batch and one comparison

Fix proven causes only and add a regression assertion where needed. Inspect `git diff --check` and the scoped diff. Stage named files only, commit and push only `qa/fix-18`. Run the smallest matching recheck once. Do not repeat a failing run for a better color. Xcode can automatically retry a failed method once inside a run. Record both attempts.

- For one core method, use `-f ui_focus=single -f ui_test=Class/testMethod` instead of `-f ui_focus=qa-18`. For several core methods use `-f ui_focus=recovery-130 -f ui_test=Class/testA,Class/testB` with the real comma-separated IDs. The single and subset modes also accept RouteSeek. Do not mix gallery cases into a core run.
- Use the dedicated widget or pan focus for that group. If the change touches a guard, use the matching named method or `qa-guardrails` if all six need coverage. List exact names with `python3 qa/cases.py qa-guardrails`. Do not launch unrelated broad suites.
- Collect with `python3 qa/collect.py NEW_RUN_ID --wait --previous FIRST_RUN_ID-1` using the real baseline attempt. Compare the corresponding frames. Review every available screenshot, including retried paths. Keep untested cases open. If images are unavailable to the chosen model, route them to a viewer and preserve the unknown verdict.
- End with the short [handoff](HANDOFF.md), a diff summary, run links, counts and genuine device-only gaps. No merge, delivery, signing or publication.
