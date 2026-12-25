# Elsepin QA handoff

## Writer, branch and revision

- Writer: Freebuff coding agent in the `bc1e61a1b7723d533a38b780` chat workspace.
- QA repository: `N3moStudio/Elsepin-QA` only (`origin`).
- Branch: `qa/fix-18` only. Never `main`. No merge, deploy, signing, secret or case-list change.
- QA base commit before this fix batch: `2fd324c450b1475cbda860c019fcd942dba3fbe6` (clean tree).
- Fix commit: the commit that adds this handoff on `qa/fix-18`; its parent is `2fd324c450b1475cbda860c019fcd942dba3fbe6`. Exact fix SHA and push status are recorded in the chat reply because the handoff cannot contain its own commit hash.
- Original public source revisions used by the historical runs: `e75e3b17bd88e4a360f1567f121f7f6630dcf7f7`, `02fa94b6f8a972b5a9948f2c80c25b1079a2314c`, `694199d2f2b338f5e2f29c15b17dc4910bff0ba6`. The QA snapshot matches original `e75e3b1` for the inspected test/UI files.
- Initial QA state from `49dc85319b5c33fefc69de608d5d8d68e4f0450d`: 208 passed, 18 failed, 2 iOS 27 cases skipped in historical records. The 18 rows in `qa/failures.csv` are observations, not 18 confirmed product defects.

## Baseline / recheck run state (QA repository)

- **QA baseline run:** NOT DISPATCHED.
- **QA recheck run:** NOT RUN.
- **Push:** BLOCKED. The connected GitHub account (`HonorableLordFishy`) is read-only for `N3moStudio/Elsepin-QA`: workflow dispatch returned `Must have admin rights to Repository.` and file update returned `Insufficient permissions ... requires 'push' or 'admin' permissions`.
- Exact blocked commands (run only after a writer with push/admin access is connected):
  - `git push origin qa/fix-18`
  - `gh workflow run validate-native.yml -R N3moStudio/Elsepin-QA --ref qa/fix-18 -f ui_focus=qa-18`
  - `python3 qa/collect.py RUN_ID --wait`
- No native QA run exists on `qa/fix-18`, so there is no QA run URL, no native pass/fail/skip result for the local fixes, and no QA screenshot artifact to retrieve yet. No Swift compiler is available in the Linux sandbox; only static checks below were run.

## Local checks executed on the fix batch

All commands below passed locally (exit 0) before commit:

- `git diff --check`
- `python3 qa/cases.py --check` — `qa-core 15`, `qa-custom-widget 1`, `qa-saved-widget 1`, `qa-pan 1`, `qa-guardrails 6`, `qa-18 18`
- `python3 -m unittest discover -s qa -v` — 7 OK
- `python3 -m unittest discover -s scripts/tests -v` — 177 OK
- `python3 scripts/check_app_identity.py` — passed
- `python3 scripts/check_appearance.py` — passed
- `python3 scripts/package_helpers.py --check` — passed
- `python3 scripts/check_source_layout.py` — passed

## Historical GitHub Actions runs (original `N3moStudio/Elsepin`)

Artifacts are **kept available** (not deleted) for an independent reviewer. All expire `2027-01-01` (UTC). Retrieve metadata independently with `gh api repos/N3moStudio/Elsepin/actions/runs/RUN_ID/artifacts` or download with `gh run download RUN_ID -R N3moStudio/Elsepin`; unauthenticated `https://api.github.com/repos/N3moStudio/Elsepin/actions/runs/RUN_ID/artifacts` also lists them. Raw evidence stays ignored in `.build/qa/hist/`; no captures/logs/media are committed.

### 1. Run `51712915085`

- URL: https://github.com/N3moStudio/Elsepin/actions/runs/51712915085
- Run number/title: 135, `Validate Elsepin · recovery-130`; attempt 1.
- Tested commit: `e75e3b17bd88e4a360f1567f121f7f6630dcf7f7`.
- Outcome: run `failure`; summary `Failed`, 25 passed, 5 failed methods (each failed in both iterations). `xfail`/retry-pass: none.
- Failed test IDs and first failed step:
  - `ElsepinFlowUITests/testRouteSearchUpdatesSavedIdentityAndMetadata` (failed, failed): `L727 Unreachable route control: "Save changes" Button` — fixture followed generic route because saved-trip lookup compared 40-char truncated `name` to 90-char `longName`; planner showed `Save route`.
  - `ElsepinFlowUITests/testRouteSearchUpdatesSavedIdentityAtLibraryLimit` (failed, failed): same `L727` fixture failure.
  - `ElsepinFlowUITests/testSelectedCustomPinRefreshesItsSavedAndRecentAddresses` (failed, failed): `L2382 XCTAssertTrue failed` — address is behind collapsed `map.pinAddressToggle`.
  - `ElsepinFlowUITests/testSuggestionResolutionKeepsRowsInPlace` (failed, failed): `L5656 XCTAssertEqualWithAccuracy 385.0 != 341.0 ± 2.0` — resolving indicator added a 44pt top safe-area row when search-area mode was off.
  - `ElsepinFlowUITests/testWhereToSearchTextFollowsInterfaceSize` (failed, failed): `L6482 Choose action` missing — panel exposes `placeSearch.showPin` / `placeSearch.planRoute` / `placeSearch.savePin`.
- Other tests in run: 25 passed, including guardrails; no skips.
- Configured device: iPhone 17 simulator, iOS 26.2, macOS 15.8.3 runner.
- Artifacts:
  - `simulator-validation-evidence` id `17822487406`, expires `2027-01-01T03:46:30Z`, 185,580,871 bytes.
  - `xctest-focused-outcomes` id `17821923827`, expires `2027-01-01T03:46:10Z`, 932 bytes.
- Named screenshot attachments in artifact:
  - Saved identity metadata: `AF56EEC2-0101-47BE-B5EB-A9A63A0B6969.png` (`final--[ElsepinFlowUITests testRouteSearchUpdatesSavedIdentityAndMetadata]`, iter 1), `F66DFA24-D3ED-4068-BC79-26F379955C0C.png` (same name, iter 2).
  - Saved identity at library limit: `C01F393F-D23A-4C37-961D-F1823AF26C35.png`, `E1862205-9893-40F6-BC85-90FCE4F1401F.png` (`final--[ElsepinFlowUITests testRouteSearchUpdatesSavedIdentityAtLibraryLimit]`).
  - Custom pin addresses: `FAC17DBA-8AEB-4B3A-94EF-35182174C06D.png`, `421192B2-C644-4FED-8E59-5B9E39D212E1.png` (`final--[ElsepinFlowUITests testSelectedCustomPinRefreshesItsSavedAndRecentAddresses]`).
  - Suggestion rows: `98C0A762-76B3-4697-9EA2-C44E02FD3CAC.png` and `2435ACD5-8D65-4578-A50F-26FEAD2172DC.png` (`first-launch-iphone-setup`); `91322377-3C6F-4794-A193-AC8BFAD95721.png`, `A4E1630A-3BF0-47AB-8C41-6F2955DAE2CE.png` (`final--[ElsepinFlowUITests testSuggestionResolutionKeepsRowsInPlace]`).
  - WhereTo size: `2B4416A5-AD5C-4EC8-AB85-C3E5B1E74F77.png`, `EE13A263-3722-4271-BBDC-10187974CA2C.png` (`final--[ElsepinFlowUITests testWhereToSearchTextFollowsInterfaceSize]`).
- Unresolved at historical time: all five defects listed above; local fixes applied, native recheck missing/blocked.

### 2. Run `51712923926`

- URL: https://github.com/N3moStudio/Elsepin/actions/runs/51712923926
- Run number/title: 136, `Validate Elsepin · recovery-130`; attempt 1.
- Tested commit: `e75e3b17bd88e4a360f1567f121f7f6630dcf7f7`.
- Outcome: run `failure`; summary `Failed`, 24 passed, 3 failed methods, 2 skipped (`testPairFromBlockedRouteSurvivesHomeAndKeepsPreview`, `testPairingStaysOpenFromSettingsAndDoctor` — iOS 27 cases). Retry-passed methods: `testPausedRouteCanAddAStopAheadAndChangeItsWait`, `testPreviewVisitsStartStopsFinishAndOverview`, `testRouteSearchCoversStartMiddleAndDestination` (`failed, passed`). `testMovingPauseResumeAndStop` failed once; the other failed methods failed both iterations.
- Failed test IDs and first failed step:
  - `ElsepinFlowUITests/testMinimalMapRetainsActiveRouteStatusPauseAndStopAndRestoresTools` (failed, failed): iter1 `L6711 Unreachable layout element: "mapInterface.enabled" Switch` (row under nav bar; wrong CollectionView swiped); iter2 `L5896 value == "1"` timeout (nested switch tap did not toggle).
  - `ElsepinFlowUITests/testMovingPauseResumeAndStop` (failed): `L4040 marker waitForExistence(timeout: 5)` failed after SUV picker; `capture()` accessibility-tree snapshot stalled main actor ~41s and caused real evidence expiry `Connection lost`.
  - `ElsepinFlowUITests/testPanelShortcutsReorderAndRemoveWithoutPersistentDeleteButtons` (failed, failed): `L5867 XCTAssertLessThan 264.0 < 190.0` — fast drag produced no reorder.
- Configured device: iPhone 17 simulator, iOS 26.5, macOS 26.7.3 runner.
- Artifacts:
  - `simulator-validation-evidence` id `17827580316`, expires `2027-01-01T05:19:59Z`, 91,048,946 bytes.
  - `xctest-focused-outcomes` id `17826374346`, expires `2027-01-01T05:18:03Z`, 944 bytes.
- Named screenshot attachments:
  - Minimal map: `65786C52-0E6C-42ED-A61F-BA9E51A57D9B.png` (iter1 final, toggle row under nav bar), `9498D8FD-912F-4462-B470-9D0FC4548654.png` (iter2 final, toggle still off).
  - Moving pause: `87802412-DB3A-472D-8B7E-AFDA760D9295.png` (`demo-route-active-light`), `A90437FB-D5E0-4C13-A03B-5B8A266713AA.png` (`map-icons-moving`), `31E52793-BF37-4A2B-9836-7CDF2204CB08.png` (`01-moving-narrow-light`), `F9F60E56-62B8-4788-A5C5-0708D6CEAB90.png` and `84E8F3CD-7182-4078-ABDE-E91FA7DA1D49.png` (`final--[ElsepinFlowUITests testMovingPauseResumeAndStop]`).
  - Panel shortcuts: `4865752D-E82B-4D3A-B531-CD1AD67253C1.png` and `6A23E702-FD27-4807-8477-25A198999868.png` (`settings-shortcuts-available`); `87597045-B6A4-46BB-A39D-76B33DB84D7D.png` and `470D16F9-234B-4B66-8E3D-7306A29FD9AA.png` (`settings-shortcuts-added`); `79C29150-5B48-4942-8743-C10DBE0D153A.png` and `479BE41C-DB25-4CD8-9CE6-966E491D80C3.png` (`settings-shortcuts-full`); `A4FC72F4-32F4-430E-B6F9-8C4DB693C102.png` and `A254BB60-A04A-4263-83DE-A0AF60B1E479.png` (`final--[ElsepinFlowUITests testPanelShortcutsReorderAndRemoveWithoutPersistentDeleteButtons]`).
- Unresolved at historical time: three failures above; local fixes applied, native recheck missing/blocked.

### 3. Run `51712905127`

- URL: https://github.com/N3moStudio/Elsepin/actions/runs/51712905127
- Run number/title: 134, `Validate Elsepin · recovery-130`; attempt 1.
- Tested commit: `e75e3b17bd88e4a360f1567f121f7f6630dcf7f7`.
- Outcome: run `failure`; summary `Failed`, 34 passed, 2 failed methods (both failed both iterations), 0 skipped. Retry-passed: `MapShareUITests/testReminderOpensBeforeWaitingGoogleDirections` (`failed, passed`). Other supporting methods passed.
- Failed test IDs and first failed step:
  - `SessionSafetyUITests/testCheckInAndSafetySettings` (failed, failed): iter1 `L29 "safety.limit" Button` missing at 72s even though `T02-active-without-limit` shows the screen (iOS 26 menu Picker AX type mismatch); iter2 `L29 "30 minutes" Button` exists but zero/not hittable inside visible menu.
  - `SessionSafetyUITests/testUnconfirmedClear` (failed, failed): `L29 "Hide" Button` frame `{{inf, inf}, {0, 0}}` and pending window expired/raced before Hide could be checked in both iterations.
- Configured device: iPhone 17 simulator, iOS 26.5, macOS 26.7.3 runner.
- Artifacts:
  - `simulator-validation-evidence` id `17826118607`, expires `2027-01-01T05:02:08Z`, 94,149,488 bytes.
  - `xctest-focused-outcomes` id `17826430684`, expires `2027-01-01T04:58:47Z`, 823 bytes.
- Named screenshot attachments:
  - Check-in/settings: `D92506CB-7BF8-449D-9E67-313F83FE3D9F.png` and `2C0E4191-82C2-40A0-A1E9-5264D0223614.png` (`T01-hourly-sheet`); `CCCCE9DF-3BE0-4DE9-8F0E-E942336DDD72.png` and `00886C25-A44C-4CE6-959C-DD10C5191625.png` (`T02-active-without-limit`); `53E1D99B-8145-4A62-9683-5D671F429581.png` (`T03-auto-stop-options`); `14A93312-8E0E-4FA3-BE03-6D318BBC00BA.png` (`T04-active-deadline`); failure attachment `CA4E6B5E-4FF5-4CA6-989D-1BF04D2BB042.jpeg` (iter2 menu visible with `30 minutes`).
  - Unconfirmed clear: failure attachments `17B1024A-EB86-47A1-8FBC-9B91A973A2A5.jpeg` (pending sheet with visible `Hide`), `0FDABE34-140D-4EA9-A3A2-039995EE800F.jpeg` (unconfirmed sheet).
- Unresolved at historical time: both Session Safety failures; local fixes applied (wider Picker/option matching, visible-option wait, Hide in `HStack`, `--wait-clear` 9s→16s, retry timeout 20s), native recheck missing/blocked.

### 4. Run `51708364724`

- URL: https://github.com/N3moStudio/Elsepin/actions/runs/51708364724
- Run number/title: 132, `Validate Elsepin · all`; attempt 1.
- Tested commit: `02fa94b6f8a972b5a9948f2c80c25b1079a2314c`.
- Outcome: run `failure`. Four failed methods in this evidence run (both iterations each in outcomes/report): joystick diagonal pan, compact save pin, deferred library load, fast speed sweep. (The `all` workflow also runs other suites; only the downloaded focused evidence is summarized here.)
- Failed test IDs and first failed step:
  - `ElsepinFlowUITests/testCloseJoystickCameraFollowsDiagonalSteeringAfterPanInBothTrayStates`: `L1314` panned predicate timed out — 100pt drag moved camera ~18.8m, below the 20m threshold.
  - `ElsepinFlowUITests/testCompactPhoneSavePinKeepsFieldsAndActionsAboveKeyboard`: `L6196 Expected reachable favorite control to report Not favorited; value: Optional()` — `simple.save` had no `accessibilityValue`.
  - `ElsepinFlowUITests/testDeferredLibraryLoadPreservesRoutesAndKeepsTabsUsable`: `L2650 Home Screen widgets` wait failed because lazy Settings row is below fold.
  - `ElsepinFlowUITests/testFastMovementSpeedSweepPublishesIntermediateValuesInBothDirections`: `L4151 XCTAssertEqual "change" != "end"` — late `valueChanged` after touch-up landed after the end trace sample.
- Artifacts:
  - `simulator-validation-evidence` id `17821901502`, expires `2027-01-01T03:33:31Z`, 224,342 bytes.
  - `simulator-document-evidence` id `17822174531`, expires `2027-01-01T03:47:59Z`, 261,410 bytes.
  - `device-validation-evidence` id `17818894364`, expires `2027-01-01T02:40:54Z`, 124,818 bytes.
- Screenshot artifacts: downloaded evidence zip contains logs/JSON only (`ui-tests.log`, `appeared.json`, `simulator-errors.log`, `simulator-build.log`, `simulator-inventory.json`); no attachment directory in this artifact. No named screenshots available from this run.
- Unresolved at historical time: four failures above; local fixes applied, native recheck missing/blocked.

### 5. Run `51717941622`

- URL: https://github.com/N3moStudio/Elsepin/actions/runs/51717941622
- Run number/title: 139, `Validate Elsepin · build-119-motion`; attempt 1.
- Tested commit: `694199d2f2b338f5e2f29c15b17dc4910bff0ba6`.
- Outcome: run `failure`; `ElsepinRouteSeekUITests/testNewMapPanWinsOverAcknowledgedJump` failed both iterations with `L214 Failed to tap "validation.releaseRouteSeekWrite" Button: No matches found`. Log showed `map.connectionStatus` `Connection lost` because the paused route + fixture-held seek exceeded the 17s evidence lifetime during the new pan.
- Artifacts:
  - `simulator-validation-evidence` id `17825373686`, expires `2027-01-01T05:02:45Z`, 112,129 bytes.
- Screenshot artifacts: evidence zip contains logs/JSON only; no attachment screenshots. No named screenshots available from this run.
- Unresolved at historical time: pan-vs-acknowledged-jump result unverified; local validation-only evidence lifetime extension while `routeSeekResult != nil && pendingSeek != nil` applied, native recheck missing/blocked.

### 6. Run `51717963531`

- URL: https://github.com/N3moStudio/Elsepin/actions/runs/51717963531
- Run number/title: 141, `Validate Elsepin · single`; attempt 1.
- Tested commit: `694199d2f2b338f5e2f29c15b17dc4910bff0ba6`.
- Outcome: run `failure`; `ElsepinFlowUITests/testWidgetFromHomeScreenGallery` failed both iterations (`failed, failed`). Gallery showed Elsepin widgets; after Add, XCTest lost contact with SpringBoard before confirming installation. Environment/accessibility disconnect, not a proven app defect.
- Artifacts:
  - `simulator-validation-evidence` id `17825313918`, expires `2027-01-01T05:00:13Z`, 56,138,680 bytes.
  - `xctest-focused-outcomes` id `17826391582`, expires `2027-01-01T04:58:26Z`, 224 bytes.
- Screenshot artifacts: only outcomes downloaded locally; evidence artifact name above contains the run screenshots/XCTest attachments. No named screenshot files extracted locally.
- Unresolved: preserved as environment-only; no app code changed; native rerun needed on a stable SpringBoard runner.

### 7. Run `51730134289`

- URL: https://github.com/N3moStudio/Elsepin/actions/runs/51730134289
- Run number/title: 145, `Validate Elsepin · single`; attempt 1.
- Tested commit: `694199d2f2b338f5e2f29c15b17dc4910bff0ba6`.
- Outcome: run `failure`; `ElsepinFlowUITests/testMyWidgetFromHomeScreenGallery` failed both iterations (`failed, failed`). One attempt could not locate the Home Screen icon; the other lost accessibility access before gallery installation could be verified. Environment-only, not a proven app defect.
- Artifacts:
  - `simulator-validation-evidence` id `17828692961`, expires `2027-01-01T05:51:26Z`, 6,116,780 bytes.
  - `xctest-focused-outcomes` id `17828353703`, expires `2027-01-01T05:49:46Z`, 226 bytes.
- Screenshot artifacts: only outcomes downloaded locally; evidence artifact name above holds the screenshots/XCTest attachments. No named screenshot files extracted locally.
- Unresolved: preserved as environment-only; no app code changed; native rerun needed.

### 8. Run `51729896896`

- URL: https://github.com/N3moStudio/Elsepin/actions/runs/51729896896
- Run number/title: 144, `Validate Elsepin · recovery-130`; attempt 1.
- Tested commit: `694199d2f2b338f5e2f29c15b17dc4910bff0ba6`.
- Outcome: run `failure`; `ElsepinFlowUITests/testLiveAppleCyclingDirections` failed both iterations (`failed, failed`) because both New York and Irvine public Apple Maps checks returned the walking fallback instead of cycling directions (including with departure time). Four supporting tunnel tests passed. Environment/provider limitation; do not fake cycling success.
- Artifacts:
  - `simulator-validation-evidence` id `17828884777`, expires `2027-01-01T06:04:05Z`, 6,624,534 bytes.
  - `xctest-focused-outcomes` id `17829267238`, expires `2027-01-01T06:02:16Z`, 367 bytes.
- Screenshot artifacts: only outcomes downloaded locally; evidence artifact name above holds the screenshots/XCTest attachments. No named screenshot files extracted locally.
- Unresolved: genuine live-provider gap; preserved as-is, no fake assertion, native rerun needed when MapKit returns cycling routes.

## Confirmed causes, minimal fixes and preserved behavior in this batch

Files changed (9):

1. `Validation/Support/ValidationApp.swift` — saved-route identity lookup uses `destinationName == longName` instead of truncated `name`; restores saved-route follow and `Save changes` path for both saved-identity tests.
2. `Elsepin/Features/Routes/RoutePlaceSearchSheet.swift` — only inserts `areaControls` safe-area inset when `allowsSearchArea` is true; while a non-route suggestion is resolving, the existing toolbar cancellation action becomes `Cancel search`. Keeps suggestion rows fixed (≤2pt), keeps cancel-search accessible, preserves route search-area behavior.
3. `Elsepin/Features/Map/RootView.swift` — `PlaceCardContent` gets `favorite` (from saved pin) and `simple.save` gets `.accessibilityValue("Favorited"/"Not favorited")`; label and UI unchanged, tour default false.
4. `Elsepin/Features/Routes/SpeedSlider.swift` — coordinator ignores a late non-tracking `valueChanged` after release applied the end event, so the final trace event is `end`; both directions and intermediate values preserved.
5. `Elsepin/Features/Settings/SessionSafetyView.swift` — pending `Hide` button wrapped in `HStack` to give a finite accessible width/frame; action still dismisses.
6. `Validation/Support/SimulatorDeviceAdapter.swift` — `--wait-clear` fixture delay 9s→16s so the pending sheet remains long enough to verify Hide before unconfirmed/retry appears; validation-only.
7. `Elsepin/Engine/SpoofSession.swift` — validation-only (`#if ELSEPIN_UI_TESTING && targetEnvironment(simulator)`) evidence lifetime extension while `routeSeekResult != nil && pendingSeek != nil` so the fixture-held paused seek survives UI inspection; production connection-loss behavior untouched.
8. `Validation/UITests/ElsepinFlowUITests.swift` — diagnostics/interaction fixes:
   - pan drag distance 100/18pt→140/25pt (keeps >20m threshold and camera-only assertion);
   - custom-pin address expands via `map.pinAddressToggle` before checking the refreshed address;
   - deferred library test lets `revealLayoutElement` scroll to `Home Screen widgets`;
   - moving route uses screenshot-only `captureLayout` for active-session evidence (same names) and marker timeout 5s→15s, avoiding the 41s AX-tree stall;
   - panel shortcut drag uses longer press, slow velocity and hold;
   - minimize helper selects the visible list containing `mapInterface.enabled`, then `setMinimizeEnabled` taps the row trailing edge instead of the stale nested switch;
   - WhereTo checks actual `placeSearch.showPin`, `placeSearch.planRoute`, `placeSearch.savePin` identifiers instead of stale `Choose action`.
9. `Validation/UITests/SessionSafetyUITests.swift` — safety pickers queried by identifier across element types; menu options wait for the visible/hittable matching button; retry-clear wait 14s→20s. Existing `Off` not-hittable assertion and all other assertions preserved.

Preserved: approved UI/design/behavior, case list/selectors, workflow permissions/secrets/signing, no raw captures/logs/media in commits, no assertion weakening, no production connection-loss bypass.

## Current status of the 18 cases

- Local fix applied, native QA recheck NOT RUN (push/dispatch blocked; no QA run URL):
  - `ElsepinFlowUITests`: `testRouteSearchUpdatesSavedIdentityAndMetadata`, `testRouteSearchUpdatesSavedIdentityAtLibraryLimit`, `testSelectedCustomPinRefreshesItsSavedAndRecentAddresses`, `testSuggestionResolutionKeepsRowsInPlace`, `testWhereToSearchTextFollowsInterfaceSize`, `testMinimalMapRetainsActiveRouteStatusPauseAndStopAndRestoresTools`, `testMovingPauseResumeAndStop`, `testPanelShortcutsReorderAndRemoveWithoutPersistentDeleteButtons`, `testCloseJoystickCameraFollowsDiagonalSteeringAfterPanInBothTrayStates`, `testCompactPhoneSavePinKeepsFieldsAndActionsAboveKeyboard`, `testDeferredLibraryLoadPreservesRoutesAndKeepsTabsUsable`, `testFastMovementSpeedSweepPublishesIntermediateValuesInBothDirections`.
  - `ElsepinRouteSeekUITests`: `testNewMapPanWinsOverAcknowledgedJump`.
  - `SessionSafetyUITests`: `testCheckInAndSafetySettings`, `testUnconfirmedClear`.
- Deliberately unresolved environment-only cases (no app change; do not fake):
  - `ElsepinFlowUITests/testLiveAppleCyclingDirections` (MapKit walking fallback in two live attempts).
  - `ElsepinFlowUITests/testWidgetFromHomeScreenGallery` (SpringBoard accessibility disconnect after Add).
  - `ElsepinFlowUITests/testMyWidgetFromHomeScreenGallery` (Home Screen icon lookup / accessibility disconnect).
- Every one of the 18 cases remains **unverified natively on `qa/fix-18`** until a writer pushes and dispatches the single QA recheck batch.

## Independent retrieval confirmation

- This handoff is committed on `qa/fix-18`; after push, any agent can retrieve it with `git fetch origin qa/fix-18` / `git show origin/qa/fix-18:qa/HANDOFF.md` or from https://github.com/N3moStudio/Elsepin-QA/blob/qa/fix-18/qa/HANDOFF.md.
- Historical artifacts listed above are public GitHub Actions artifacts kept alive until `2027-01-01`; an agent can independently enumerate them via `gh api repos/N3moStudio/Elsepin/actions/runs/RUN_ID/artifacts` and download with `gh run download RUN_ID -R N3moStudio/Elsepin`.
- QA-recheck artifacts and run URL do **not** exist yet because dispatch/push are blocked by the read-only GitHub connection.

## Next owner and next action

1. Connect a GitHub account with write/admin access to `N3moStudio/Elsepin-QA` (or have the authorized writer push this branch).
2. Run `git push origin qa/fix-18`.
3. Dispatch exactly one baseline/recheck batch: `gh workflow run validate-native.yml -R N3moStudio/Elsepin-QA --ref qa/fix-18 -f ui_focus=qa-18`; collect with `python3 qa/collect.py RUN_ID --wait`; then record the new run ID/URL/SHA/outcome/screenshots here.
4. Genuine device-only gaps: live Apple cycling routes depend on MapKit provider data; SpringBoard widget gallery tests depend on simulator accessibility stability; production tunnel/signing/device location verification cannot be replaced by simulator fixtures.
