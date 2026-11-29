# Game audit of the Phase 1 slice: partial findings and handoff

Written 2026-11-29 about 20:00 UTC by the thread "Audit game design, gameplay and feel". Lawson asked for a full fresh-eyes audit of Design, Gameplay, and Animations and interactions, then asked all work to pause because the usage limit was near. This file holds what was found before the pause. **The audit is about one quarter done.** Nothing in the game was changed.

Audited build: PR #9, branch `claude/project-thread-da91tw`, commit `60d21bf`.

## Handoff

**Done**
- Built the slice. `pnpm test` passes (80 tests), `pnpm build:web` builds.
- Read all of `packages/game/src` (the client) and GDD sections 1 to 8.5, 12.1, 15 to 17.2, and ROADMAP.
- Played the first 9.5 minutes on a PC window (1920x1080) with real clicks and keys, at a human pace, with screenshots.

**In progress (stopped mid-way)**
- The play session. Reached: seven floors open, six managers hired, player level 2, two Golden Sprouts caught.

**Next, in this order**
1. Study the chest reveal frame by frame (Welcome Chest, Wooden, Copper) and the Reveal theatre for all eleven tiers.
2. Open and judge the Cards panel, a card level-up, planting, the Replant panel, Settings.
3. Play on phone sizes with a real phone pixel ratio (390x844 at 3x, 360x800 at 3x, 375x667 at 2x), in landscape, and on 1366x768, 1440p, 4K and ultrawide.
4. Play on to floor 10 and the first Replant (about 40 minutes), or load a late save.
5. Save, reload and time-away checks.
6. Check art PR #17 (redrawn floor 4 potter and nine other notes) and merge it if it passes. **Not started. Not merged.**
7. Write the final prioritized list per aspect and give it to the Phase 1 build thread.

**Open questions**
- None for Lawson.

**Where the working files are** (the session's scratch folder is lost when it ends)
- `/mnt/project-files/audit/game-2026-11-29/scripts/`: the Playwright play scripts (`lib.cjs`, `a_first.cjs`, `b_play.cjs`). Run with `NODE_PATH=/opt/node22/lib/node_modules node <script>` against `npx vite preview --port 4173` in `packages/game`. The scratch folder path inside `lib.cjs` must be changed to the new session's.
- `/mnt/project-files/audit/game-2026-11-29/saves/`: browser saves to resume from. `save_a.json` is at 0:39 (floor 2 just opened), `save_b_chest.json` at 2:35 (a Wooden Crate waiting), `save_c_end.json` at 9:36 (seven floors).
- `/mnt/project-files/audit/game-2026-11-29/shots/`: nine screenshots that show the findings below.

## Findings so far

Each finding says how it was found: **played** (seen on screen), or **code** (read in the source, not yet seen on screen).

### Gameplay

| # | Priority | Finding | How found |
|---|---|---|---|
| G1 | High | **The Coins counter still garbles.** Between about 1:30 and 2:40 of play the number in the top bar turned into flat light streaks across the bar (`shots/b03_unlock_managers.png`, `b05`, `b26`). This is the bug Lawson reported on 2026-11-28. It came and went: at 9:36 the scale read normal. Likely cause, not yet proven: in `engine/ui.ts`, `pop()` calls `clock.killOwner()`, but `Clock.update()` moves the running jobs to a local list first, so a pop started from inside another job (a coin landing) cannot stop the old one. The old pop then ends, forgets the resting size, and the next pop takes a half-squashed size as the new resting size. | played, cause from code |
| G2 | High | **A PC window shows only about two floors.** The view is 640x360 art pixels at every PC size (1080p, 1440p and 4K all scale up the same view), and the top and bottom bars take 80 of the 360. A phone held upright shows about six floors. When floor 2 opens the camera moves up and floor 1 leaves the screen (`shots/a11_floor2_open.png`), so from the first minute the player scrolls to reach floors they need to tap. About 140 pixels each side of the tower are empty. The brief says mouse and keyboard first. | played |
| G3 | High | **Pip's speech bubble covers the floor the player is told to tap.** On PC the bubble hides the bottom third of floor 1, with its progress bar, during the first taps (`shots/00_pc1080_fresh.png`). | played |
| G4 | Medium | **Banners land on top of things.** "Quest done!", "New floor!" and "Not enough Coins yet" hang over the next floor's name and its Open button. Taps on a button that cannot be afforded each queue a banner, so they keep playing for seconds afterwards, also over an open panel and over a chest reveal (`shots/b26_chests_panel.png`). | played |
| G5 | Medium | **The income number counts floors nobody is harvesting.** The top bar showed +114/s with no manager hired. The player is not getting that. | played |
| G6 | Low | Pacing of the first seven minutes matches the design: level 25 at 0:31, floor 2 at 0:39, floor 3 at 1:07, Welcome Chest at 1:31, first hire at 1:41, floor 4 at 2:14, floor 5 at 2:50, floor 6 at 4:54, floor 7 at 6:58. Player level was only 2 at 9:36 (design: level 3 at 7:00). One run, so check again. | played |
| G7 | Low | `pnpm check` fails on a fresh checkout until the content bundle has been built once. | played |

### Animations and interactions

| # | Priority | Finding | How found |
|---|---|---|---|
| A1 | High | **Buying a level has almost no feedback.** Six small particles and a small pop on the level text. The button shows a bare number, with no word, no count of levels and no gain. Unaffordable is flat grey, affordable is flat green. This is Lawson's ask of 2026-11-28, confirmed. | played |
| A2 | High | **The chest reveal does not own the screen.** During the Welcome Chest the top bar, quest note, Pip's bubble, floor labels and a banner all showed through or over it, and its title sat on a floor's name (`shots/b03_unlock_managers.png`). The frame-by-frame study is still to do. | played |
| A3 | Medium | **Floor labels sit on the art.** Name, level and rate are bare outlined text over workers and props. The gold "Lv" is hard to read on light walls. At a milestone, "Milestone!" and "Twice as fast!" overlap the "Tap!" hint and the floor name (`shots/a06_milestone25_150ms.png`). | played |
| A4 | Medium | **Panels and bars are plain.** The bottom bar is a flat brown strip. The Chests panel is one row on a large empty parchment. | played |
| A5 | Medium | Workers and managers swap between two poses with nothing in between. Only the hemp patch (floor 3) grows its crop; the other floors' plants do not change through a cycle. | code |
| A6 | Low | Pip says "Tap to open it" but the Welcome Chest appeared to open with no tap. Check in the reveal study. | played, not confirmed |

### Design (built game against the design documents)

| # | Priority | Finding | How found |
|---|---|---|---|
| D1 | Medium | The chest screen shows no odds and no pity counters. GDD 8.3 rules 5 and 8 ask for both, and Lawson's brief asks for shown odds. | code |
| D2 | Medium | The quests feature unlocks at floor 4, but there is no quests panel, only the one pinned line. | code, played |
| D3 | Medium | Manager abilities have no buttons (already listed in the slice's handoff). | code |
| D4 | Low | The bottom bar starts with the buy-mode button and settings. GDD 16 says it starts empty, and GDD 5.6 says buy modes appear after the first milestone. | played |
| D5 | Low | The Combo meter is one plain bar. GDD 6.3 asks for 10 segments. | code |
| D6 | Low | Time away is measured from the PC clock alone (`main.ts`). The clock rules of GDD 15.2 are not built yet. This belongs with the save format work already listed as a known gap. | code |

Good, and worth keeping: the first minute teaches itself, the construction scene when a floor opens is charming, the art holds together, and the numbers follow the design closely.
