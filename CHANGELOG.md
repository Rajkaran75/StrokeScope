# StrokeScope — Changelog

All notable changes to the app, newest first. Dates are Pacific.

## 2026-12-26 — Step 5 hotfix: camera start restored (build 2026-12-26-step5-hotfix)

- Step 5 sound removal accidentally removed the Player motion switch the code still reads and left a call to the removed audio threshold function; page failed on load / camera would not start (found by Claude).
- Hotfix restores the motion switch (log-only, never marks a shot) and removes the stale call. No microphone returns; pose remains primary, manual unchanged.
- Verified: JS syntax clean, all element ids present, headless page load OK, regression ALL PASS. iPhone retest is verification.

## 2026-12-26 — Step 5: sound detection removed (build 2026-12-26-step5-no-audio)

- Raj decision: hall too loud. Microphone is no longer requested (getUserMedia audio:false); impact-sound toggle, live hit meter, audio source picker, 5-hit calibration, audio+motion coincidence, tap transients and audio telemetry removed.
- Pose remains primary auto-marking; motion remains support telemetry only; manual marks unchanged (contact back-dated 350 ms, no audio snap).
- Session log: audio_detector:false, motion-only telemetry/auto_marks, detection_report.motion_support.
- Headless regression ALL PASS; iPhone retest is verification.

## 2026-12-26 — Step 4 geometry + honest audio (build 2026-12-26-step4)

- Wrist speed and elbow angle now aspect-corrected (landscape horizontal motion was under-counted ~1.8x); pose can also fire on wrist speed in player-heights/s (>=3.2), distance-independent.
- Calibration now reports hits indistinguishable from room noise instead of claiming ready. Manual toast no longer claims corrected to contact.
- Headless regression ALL PASS; iPhone retest is verification.

## 2026-12-26 — Step 3 diagnostics after club test (build 2026-12-26-step3)

- Club test Dec 26: 8 manual marks, pose 0/8, audio+motion 0/8. This build does not claim to fix detection; it makes the next test diagnosable.
- Logs camera-delivered fps, releases stale auto-lock, keeps per-arm pose history, records pose evidence around each manual tap, groups double taps, and holds a screen wake lock.
- Verified headless: regression tests ALL PASS. iPhone retest by Raj is the real verification.

## 2026-12-24 — Multi-AI review fixes: clip hole, arm switch, guard, report

- **Clip hole:** `recordShotAt` now copies buffered frames through `contactTime + timing.post`, so a back-dated manual mark no longer strands the ~400 ms after contact (follow-through / ball leaving racket).
- **Arm switch:** when the tracked arm flips, pose motion history resets and samples carry their arm; velocity is never computed across arms, so a visibility change cannot invent a swing.
- **Guard fails closed:** no bbox, zero player height, or pose evidence older than 1 s reads `no-lock`, never `good`; audio+motion cannot pin during pose loss.
- **Detector report:** merged manual taps stay in the denominator; only kept detections earn credit (rejected guard/cooldown rows no longer count).
- Verified: `node tests/regression-2026-12-24.test.js` — 7 checks failed pre-fix, 8/8 pass post-fix; extracted JS `node --check` clean. Headless only; iPhone retest still needed.

## 2026-12-12 — Guard v2 + visible replay navigation + card-collapse fix (local, not yet pushed)

- **Guard v1 failed its first field test** (Raj's Dec 12, 2:17 PM screen recording): camera pointed at the wall, a partial body at the frame edge auto-locked, "Pose stroke detected" pinned a ceiling clip as Shot 1 of 4. Root cause: v1 checked player height only, and a partial body close to the camera is tall, so it passed the 25% test. Height alone cannot tell "player at the table" from "torso at the edge during setup."
- **Guard v2:** auto-marking (pose, audio+motion) now requires ALL of: player locked; bbox height ≥ 25% of frame height (`MIN_PLAYER_HEIGHT_FRAC`); bbox center within x [0.20, 0.80], y [0.15, 0.85] (`CENTER_X_MIN/MAX`, `CENTER_Y_MIN/MAX`); bbox not touching the left/right edge within 2% (`EDGE_MARGIN_FRAC`); both shoulders and both hips visible at visibility ≥ 0.5 (`CORE_VIS_MIN`). All tunables. Head/feet clipping top/bottom is normal TT framing and does not reject. Bbox is EMA-smoothed and reset on lock/unlock so a stale box from a previous player cannot pass/fail the next. Banner names the failing condition ("Player at edge — center the player" / "Player off-center — center the player" / "Player partly out of frame" / "Player too small — move closer" / "No player locked — tap player" / green ON). Manual MARK SHOT always pins, warning toast names the issue. Rejections logged as `rejected_guard_edge_clipped` / `rejected_guard_off_center` / `rejected_guard_partial_body` / `rejected_guard_player_too_small` / `rejected_guard_no_player_locked` in existing session rows — no schema change.
- **Replay navigation visible:** Prev/Next shot are now large half-width buttons (52 px) on their own row in the fullscreen controls instead of sharing a wrapping row with five other buttons; secondary controls (restart/step/loop/speed) shrunk. Also fixed desk `.speed-btn` styling leaking into the overlay (dark text on black). Timeline was already confined to the current shot in code, but the time label divided frame count by the fps estimate and read 0:06 for a ~2.25 s clip; it now uses real frame timestamps and reads "position / duration" within the shot (e.g. 0:01 / 0:02). Label/timeline update before bitmap decode so scrubbing feels instant.
- **Instruction cards actually collapse now:** the previous build set `introSection.hidden = true` on camera start, but `.intro { display: grid }` overrides the UA `[hidden]` rule, so the cards never disappeared on device. Added `.intro[hidden] { display: none; }`; restored on stop as before.
- Untouched: `clipTiming`, contact estimation, capture pipeline, fullscreen overlay structure, Review mode, detection thresholds beyond guard gating. `buildReplay` gained only segment start/end timestamps for the time label.
- Verified: extracted JS `node --check` clean; protected functions byte-identical (`captureFrame`, `clipTiming`, `recordShotAt`, `analyzeMotion`, `drawPoseOverlay`, `applyFollowTransform`, Review `rvTogglePlay`/`rvStepFrame`/`rvScrubTo`). Headless-Chrome harness (test copy with injected hook, synthetic landmarks/shots, 500×828 viewport — Chrome clamps width): **32/32 checks pass** — partial-body-at-edge rejected as edge-clipped despite height 0.8, centered full player good, too-small/off-center/partial/no-lock states, banner wording per condition, manual pins at edge with warning toast, cards hide/restore, LAST 4 opens Shot 1 of 4, timeline max = shot frames−1, scrub confined, Prev/Next in-viewport (234×52) and hit-testable, no auto-advance after 3.5 s looping, time label from timestamps. Screenshot `guard-v2-check.png` shows Shot 2 of 4 with large Prev/Next row. Still unverified: real iPhone behavior, real courtside bbox/visibility values (are center/edge/core thresholds right for Raj's usual phone placement — could reject legitimate wide-stance framing at the table edge?), audio backup still too quiet pending 5-hit recalibration. Not pushed to GitHub yet.

## 2026-12-12 — Marking guard + framing prompt + one-shot-at-a-time replay (local, not yet pushed)

- **Why:** Raj's Dec 12 field test pinned junk clips during setup (camera at face/ceiling), the player was too small/far with no warning, toasts overlapped, and replay played all marked shots as one combined video with no chance to review a single shot.
- **Marking guard:** automatic pose and audio+motion marks now fire only when a player is locked AND big enough in frame — tracked-player landmark bounding-box height ≥ 25% of frame height (`MIN_PLAYER_HEIGHT_FRAC = 0.25`, tunable; EMA-smoothed). Guard rejections are logged in the session export (`rejected_guard_player_too_small` / `rejected_guard_no_player_locked`) using the existing pose/auto mark rows — no schema change. Detection thresholds themselves unchanged.
- **Manual MARK SHOT always works** (ground truth) but warns via toast when framing is bad: "Player too small — clip may be unusable" / "No player locked — clip may be unusable", while still pinning.
- **Framing prompt:** detector banner now states the framing problem plainly — "No player locked — tap player", "Player too small — auto-marking paused" (with measured % vs needed % and "move phone closer or zoom"), or the existing green ON banner when framing is good. Banner refreshes ~every 800 ms while locked. The intro/instruction cards collapse once the camera starts (restored on stop) to reclaim screen.
- **Toast queue:** toasts show sequentially (~1.2 s each, max 3 queued, consecutive duplicates dropped) — no more "Shot marked" rendering over "Shot clip pinned".
- **One shot at a time in fullscreen replay:** opening replay shows a single shot and loops that shot only — it never auto-advances into the next. LAST 4 opens at the first of the last four; "‹ Prev shot" / "Next shot ›" buttons move between shots (disabled at the ends), label always reads "Shot N of M". Timeline scrub, step, restart, and Loop contact all operate within the current shot only. Fullscreen overlay, auto-hide controls, and speeds unchanged.
- Untouched: `clipTiming`, contact estimation, capture pipeline, fullscreen overlay structure, Review mode.
- Verified: extracted JS `node --check` clean; protected functions byte-identical (`captureFrame`, `clipTiming`, `recordShotAt`, `analyzeMotion`, `drawPoseOverlay`, all Review functions). Headless-Chrome harness (injected into a test copy, synthetic pose states + synthetic shots, phone viewport): 25/25 checks pass — framing states, banner wording for no-lock/too-small/good, auto guard pins nothing when unlocked or too small and logs the rejection, pins when framing good, toast queue order, LAST 4 opens Shot 1 of 4, playback loops within the shot with no auto-advance across the boundary, Prev/Next switch segment and reset index with end buttons disabled, step clamps at shot boundaries, LAST 1 is a single latest shot. Screenshot `framing-guard-check.png` shows fullscreen "SHOT 2 OF 4" with Prev/Next controls. Still unverified: real iPhone behavior, real pose bbox sizes courtside (is 25% the right threshold for Raj's usual distance?), and whether the guard feels too strict/loose in a real rally — needs his retest. Not pushed to GitHub yet.

## 2026-12-12 — Replay TRUE FULLSCREEN redo (local, not yet pushed)

- **The previous fix below failed on Raj's iPhone** (his Dec 12 screen recordings): replay stayed a narrow portrait column with black bars, skeleton/TRACKED still drew over it, and MARK SHOT/panels never faded. The 82svh width cap made tall portrait frames narrower, not larger. That approach is removed entirely — no stage-aspect sizing, no page-chrome fade, no skeleton toggle.
- **Replay is now a fixed full-viewport overlay** (`#replayOverlay`, `position:fixed; inset:0; z-index:1000`, black). Entering replay moves ONLY the replay canvas into it; the canvas fills the viewport with `object-fit: contain`, so a portrait frame on a portrait phone is as large as the phone allows. Body scroll is locked while replaying.
- **Inside fullscreen, only:** the video, a "✕ Live" close button, shot label ("Shot 2 of 4"), and minimal controls — play/pause, timeline scrub, restart, step ‹/› 1 frame, Loop contact, speed 1×/½×/⅕× (synced with the replay-desk buttons). Controls auto-hide after 2.5 s while playing; tap video toggles; paused/ended = visible. Escape also exits.
- **No MARK SHOT, no detector/auto-marking panels, no banners, no skeleton, no TRACKED label in replay** — the pose canvas and all page UI physically stay in the page behind the overlay, so they cannot render over it. Exiting moves the canvas back into the viewer, restores live view, and recomputes the preview/pose follow transform exactly as before.
- Presentation only: capture, detection, clip timing (`clipTiming` pre/post), contact estimation, pose geometry/tap-to-lock, and Review mode untouched.
- Verified stronger than last time: extracted JS `node --check` clean; 30 protected functions (capture, detection, timing, pose, Review player) byte-identical to the previous build; static assertions pass (overlay fixed/inset/z-index, contain, scroll lock, no dead code from the failed fix). **Headless Chrome render check** (synthetic 405×720 portrait frames, phone-size viewport): overlay and canvas rects exactly fill the viewport, canvas parent is the overlay, pose canvas `display:none` in the page, controls auto-hidden after 2.5 s, center of screen hit-tests to the replay canvas, MARK SHOT not reachable; screenshot saved as `replay-fullscreen-check.png`. Exit check: canvas back in viewer, overlay hidden, scroll unlocked. Still unverified: real iPhone Safari behavior (safe-area insets, tap targets) — needs Raj's courtside retest. Not pushed to GitHub yet.

## 2026-12-12 — Replay presentation: frame-aspect stage + auto-hiding chrome (FAILED on device, superseded by fullscreen redo above)

- **Replay stage matches the stored frame.** Raj's Dec 12 screen recording: phone held portrait, so stored frames are portrait, but replay showed them `contain`-fitted inside the fixed landscape stage — small player, black bars. Now the viewer adopts the current frame's real aspect ratio (`fitReplayStage` sets `--replay-aspect`/`--replay-ratio` in `buildReplay`/`drawReplayFrame`), fills the available width, and caps width by viewport height (82svh) so tall portrait frames still fit on screen. Returning to live (`setLiveMode`) clears the aspect vars, restoring live stage geometry, and recomputes the preview/pose follow transform for the restored size.
- **Non-video UI auto-hides during replay**, mirroring Review mode: after 2.5 s without interaction while playing, the MARK SHOT row, detector banner, fps notice, status line, side panels (incl. replay desk controls), replay badge and skeleton toggle fade out (opacity only, no layout shift). Tap the video to bring them back, tap again while playing to hide immediately; any interaction elsewhere resets the timer; paused/ended/stepped = controls visible.
- **Skeleton hidden by default in replay.** The pose canvas (skeleton dots + TRACKED label) no longer draws over the replay; a small "Skeleton" toggle in the viewer corner brings it back (note: it shows the live pose overlay — no pose is stored per recorded frame). Live mode unchanged.
- Presentation only: capture, detection, clip timing (`clipTiming` pre/post), contact estimation, pose geometry/tap-to-lock, and Review mode code untouched.
- Verified: extracted inline JS passes `node --check`; a 62-check static/logic harness passes — protected functions (capture, detection, timing, pose geometry, Review player) byte-identical to the previous build, new code paths present, and the extracted stage/chrome helpers simulated (portrait/landscape aspect, cache, clear, 2.5 s hide, tap-to-show, paused-visible, live no-op). Real iPhone behavior (aspect fill, tap targets, svh cap) not yet verified — needs Raj's courtside retest. Not pushed to GitHub yet.

## 2026-12-07 — Review video player (separate capability, synced to GitHub 2026-12-08)

- **New "Review video" mode, separate from live capture.** A Live capture / Review video tab sits above the workspace. Review mode loads a recorded game video from the device (file picker, `URL.createObjectURL` — on-device, nothing uploads) and plays it in its own player. The camera is never started, and leaving Review mode returns to the live screen with the camera off (Start camera again). No live-capture or live-playback code was modified: all 29 live functions are byte-identical to the 2026-11-24 build, and the only edit to existing markup is an `id` on the live stage. One intentional touchpoint: the Space/arrow key handler now routes keys to the review player while Review mode is active, so Space cannot mark a phantom shot there.
- **Seconds-per-frame slow mode.** A "Seconds per frame" number input at the top of the review screen (default 2 s, 0.1–10 s) plus a Slow frames toggle. Once on, playback holds each frame for that many seconds before advancing — at 2 s/frame a 60 fps clip shows one frame every 2 seconds, starting from wherever the playhead is. Built for studying paddle angle at ball contact, which is too fast even at ¼×. Frame rate is auto-detected on load via `requestVideoFrameCallback` (smallest gap between presented frames' mediaTime, so a slow decoder still reports the true rate) with a 60 fps fallback; the detected rate is shown in the frame label.
- **A–B replay loop.** Set A / Set B buttons mark the start/end at the current frame (B must be after A); the segment loops continuously. Works with slow mode (the loop replays frame by frame at the set hold time) and independently (normal-speed loop), and slow mode works without a loop. Step buttons (‹ 1 frame / 1 frame ›) move one frame and wrap at the loop ends.
- **Auto-hiding controls.** Play/pause, the progress bar and all overlay controls fade away 2.5 s after the last touch while playing, so nothing covers the video on a held frame; a tap on the video brings them back. Paused, the controls stay visible. The top bar (Open video + seconds-per-frame) stays visible — it sits above the video and never covers the picture.
- **Hold-and-drag progress bar.** Press, hold and drag the bar to scrub; the video shows the frame at that position while held, and playback (slow or normal) resumes from there on release. Holding counts as interaction, so auto-hide stays off mid-drag.
- Verified headless against the real 120 fps test video (`test_1.mp4`): 34/34 functional checks pass (mode switch, file load, 120 fps probe, slow-mode frame timing, A–B set/validate/wrap in both modes, auto-hide + tap-to-show, drag scrub + resume, frame step, exit to live), plus 16/16 frame-math unit checks and a clean `node --check`. The two failed resource loads in the headless run are the pre-existing Google Fonts + MediaPipe CDN fetches, blocked in the sandbox — not this change.

## 2026-11-22 — Replay framing fix (synced to GitHub 2026-11-24)

- **Replays framed the wrong place.** The courtside test at Tacoma on Nov 22 showed replays cropping the player out — bench, bag and floor in frame, skeleton drawn on the bag. Three causes, fixed together:
  - Replay canvas used `object-fit: cover`, cropping the recorded frame to fill the screen. Now `contain` — the full frame is always visible.
  - Front-camera capture crop mirror error corrected.
  - Live preview transform, pose overlay and tap-to-lock now share one exact geometry mapping, recomputed on resize, video resize and fps step-down.
- Verified with a numeric geometry harness, 17/17 checks. That is geometry proof only — the live-capture retest at a club session is still the remaining check.
- `index.html` in this commit is the live build as of 2026-11-24. The repo had lagged at the 2026-10-15 build until this sync; from now on the current build is pushed after every major change.

## Unreleased

### Fixes — static audit 2026-10-15 (in local review, not pushed)

- **Tap-to-track mirrored on the selfie camera.** The preview is CSS-mirrored for
  the user-facing camera but pose landmarks are not; the tap-to-flag math never
  un-mirrored, so with the default camera it flagged the mirror-image position
  and the 0.38 gate then rejected the real player (or snapped to the wrong one).
  Fixed: tap x is un-mirrored for `facingMode === 'user'`.
- **Phantom wrist-velocity spikes on arm-side flips.** When both wrists were
  visible and the tracked side flipped between pose results, velocity was
  measured wrist-to-wrist across the flip — a ~5/s fabricated spike that could
  fire a phantom stroke. Velocity is now measured against the previous sample
  of the same arm only, and the 450 ms sweep window is same-arm only.
- **Stale tracked player across camera restart/flip.** `trackedAnchor` survived
  `stopStream`, so a flipped or restarted camera kept gating on the old view.
  Now cleared; the coach re-flags.
- **Follow deadband did not deadband.** The "move only past the deadband" math
  added the deadband portion back in (`+ sign·db·smooth`), reducing it to an
  on/off gate; the window chased into the deadband instead of resting at its
  edge. Now only the beyond-deadband portion moves. Also removed a dead
  y-clamp line that was immediately overwritten.
- **Marked shots could vanish silently.** A pending shot with fewer than 4
  captured frames was dropped in `finalizeReadyShots` with no log. Now logged
  to `manual_events` as `shot_dropped_few_frames` with an on-screen warning.
- **Wake lock (DFMEA #6).** The DFMEA prescribed it; it was never implemented.
  Screen wake lock is now requested on capture start, released on stop, and
  re-requested when the tab becomes visible again.
- **Camera fallback.** `min: 1280` width made `getUserMedia` throw
  `OverconstrainedError` on low-end devices — no camera at all. Now falls back
  to unconstrained video on that error.
- **Silent mic deafness.** If the AudioContext stays suspended past the start
  tap (iOS), the analyser feeds zeros and audio detection goes deaf with the
  meter sitting at 0. Now surfaces an explicit warning after 1.5 s.
- **Tab-hidden fps false positive.** Frame intervals across a hidden gap read
  as a stall and could trip the fps guard into a spurious step-down. Timing
  resets on return to visible; hidden duration is logged to settings changes.
- Minor: `tapTransients` capped at 400 entries; capture canvas is no longer
  reallocated every frame.

### Planned

- Security review pass: SRI-pin the MediaPipe CDN script, evaluate self-hosting
  the pose model files and the Google Fonts, confirm nothing phones home.

## 2026-10-12 — v2: pose auto-marking + detection report

- Renamed to **StrokeScope** (user's pick).
- **Pose-based auto-marking:** tap "Track player," tap the player once, and the
  on-device MediaPipe pose model marks strokes from the wrist-velocity spike
  plus elbow sweep inside a ~450 ms window. Neighboring tables are ignored.
  Manual MARK stays as the backup/override.
- **Auto-follow framing:** once tracked, a smoothed crop follows the player
  side to side (deadband so small sways don't jitter); falls back to full
  frame if the player is lost. Applies to stored clips, not just preview.
- **Detection report panel:** manual taps are ground truth; every auto
  detection matches a tap within ±500 ms. Per detector (pose-gated,
  audio+motion) it shows caught count, recall on tapped shots, misses with
  timestamps, and "unmatched" (never "false"). Recomputes live as you tap.
  Exported log schema is now v1.3.
- Third field-test log analyzed (169 s): 14/14 manual marks kept, 2 auto marks
  kept via audio+motion coincidence, tap blanking fixed, calibration threshold
  landed ~4.4. Snappiness traced to the camera delivering 14.7 fps effective
  (~68 ms between frames) against 60 requested.

## 2026-10-11 — fps guard

- Live fps pill on the video (turns red under 24 fps).
- Auto step-down from 720p to 480p after 3 slow seconds, with an on-screen
  banner; plain "low light" hint if still slow. Guard state recorded in the
  exported log.
- Automated checks can't exercise a real camera — the next pasted session log
  is the proof.

## 2026-10-08/09 — detection retune + playback upgrades

- Relative audio threshold via 5-hit calibration (replaces the fixed 22 that
  sat far above real 5–9 hit transients), 200 ms tap blanking, snap-to-onset
  marking. Log schema v1.1.
- Playback: frame-step, loop-around-contact replay, 60 fps capture attempt,
  scrub bar.
- Second field-test log analyzed (101 s): 9/9 manual marks kept, 0 auto kept —
  the data that drove the retune.

## 2026-10-08 — session-log export instrumentation

- Export session log: compact JSON of detector firings, confidence scores,
  manual marks and flags, ~10 Hz audio/motion telemetry. Numbers only — no
  video, no pose frames. Designed for paste-back diagnosis.
- Per-clip download buttons for marked shots.
- First field test ran (video recorded, replay tried; on-device only, no
  telemetry by design).

## 2026-10-06 — v1

- Live capture with auto/manual shot marking (audio onset + motion-region
  coincidence), last-1 / last-4 clip replay at 1×/½×/⅕×, 5-hit calibration,
  noisy-hall mode (manual marks lead), everything on-device.
- DFMEA: 12 failure modes, saved with the project. Follow-on rundown of
  FMECA, FTA, STPA, DVP&R, 8D delivered as a companion doc.
