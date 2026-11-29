# Game audit of the Phase 1 slice: Design, Gameplay, Animations and interactions

Finished 2026-11-29 by the thread "Audit game design, gameplay and feel". Lawson asked for a full fresh-eyes audit of the built game in three aspects. This file is the result: a ranked list of what to fix, per aspect. **Nothing in the game was changed.** Fixes belong to the Phase 1 build thread.

Audited build: PR #9, branch `claude/project-thread-da91tw`, commit `60d21bf` (still the head of that branch when this was written).

## How it was audited

- Built the slice (`pnpm test` passes with 80 tests, `pnpm build:web` builds) and read all of the client (`packages/game/src`) and the design documents it is built from.
- Played it in a real browser engine with real clicks, keys and touches at a human pace: the first ten minutes on a 1080p PC window, then a late save through Growth Spurt, floor 10 and the first Replant, then nine screen sizes (PC 720p to ultrawide, three phones upright, a phone sideways, a tablet).
- Studied the chest reveal frame by frame for four rarities and a real Copper Chest.
- Tested saving: reload, 10 minutes away, 8 hours away, 30 days away, the clock set back, and damaged save files.

Each finding says how it was found: **played** (seen on screen) or **code** (read in the source and not seen on screen).

**Not covered:** sound was not heard (the test browser has no speakers; the code shows placeholder tones and no music, which the slice's own handoff already lists). The Windows app itself was not run, only the same game in a browser. Phones were emulated at their real sizes and pixel ratios, not held in a hand.

## The ten things to fix first

Ranked across all three aspects. Details are in the tables below under the code in brackets.

1. **The Coins counter breaks and stays broken** (G1). Proven, with the cause. Fast tapping in the first minute stretches the number and the coin icon into flat streaks until the game is reloaded.
2. **A phone cannot read it or hold-tap it** (G8, G9, G10). The small text is about 5 pixels tall on a phone, the buttons are about two thirds of a fingertip, and holding a finger down does nothing.
3. **A PC window shows two floors of a ten-floor tower** (G2, G11). Every PC size shows the same small view with empty sides, and the top bar's chips sit on top of the newest floor.
4. **Buying feels like nothing** (A1, A4). Lawson's ask of 2026-11-28. Six small particles, a bare number on a flat button, plain panels.
5. **The chest reveal does not own the screen** (A2, A7 to A10, A6). The chest is tiny, the rest of the game shows through, it plays on top of an open panel, and the very first chest opens by itself.
6. **Features arrive silently or in a pile** (I1 to I6). Lawson's ask of 2026-11-29. Five new things land inside ten seconds at 1:31, most unlocks have no moment at all, and seven unlocked features have no screen.
7. **The first Replant, the biggest moment of the slice, is flat** (A11, D7). A small ring and three banners. The panel does not say what the player gains.
8. **Banners and Pip's bubble cover what the player needs** (G3, G4, G12).
9. **Important states are invisible** (G5, G13, G14, A12). Timed boosts, what a Golden Sprout gave, an active Growth Spurt, and an income number that counts floors nobody is harvesting.
10. **Chest odds and pity counters are not shown** (D1). The design and Lawson's brief both ask for them.

## How the game introduces itself (Lawson's ask of 2026-11-29)

### Lawson's direction on progression

Lawson's three messages in the project chat on 2026-11-29, word for word, for the second-pass thread:

> When the initial audit is finished, run a new sub-agent under Fable 5.2 with extra effort that audits that against the current roadmap and adds any new creative ideas/fixes.

> Such as a "tutorial" with slow progression unlocks, so not everything is thrown at the player at once. Opening a boring small "Book" button that holds so many confusion options leaves you not knowing where to start - so maybe its worth having an agent look into working everything into a good balance of progression, minimizing complication and maximizing fun, creativity, animations, satisfying rewarding unlocks, etc.

> They do not need ot and should not all unlock after the tutorial - I just mean gradual unlocks,that are gradiently introducied via tutorial indicators and explanations.

In short: gradual unlocks spread through play, each one introduced when it arrives with an on-screen indicator and a short explanation. Not one tutorial with everything opening at its end, and no catch-all menu.

### What the build does today

**There is no Book button in this build.** The bottom bar holds a buy-mode button, Chests, Cards, Replant and a settings gear. The remark may be about the other version of the game Lawson is comparing. The risk it describes is real for this build too, as I6 shows.

What the design asks (GDD 16): one new thing at a time, nothing locked shows more than a silhouette and a one-line hint, and the bottom bar starts empty and gains buttons as features unlock. The design lists 15 unlocks in the first 16 minutes.

What the build does, as played:

| Time | What unlocked | What the player saw |
|---|---|---|
| 0:00 | Tap to harvest | Floor 1, Pip with a speech bubble, a quest line, three chips in the top bar (Coins, level, Gems), and a bottom bar that already has a buy-mode button and a settings gear |
| 0:31 | Milestones | "Milestone!" and "Twice as fast!" on the floor. Good moment, but the words overlap the floor's name |
| 0:39, 1:07 | Floors 2 and 3 | A construction scene. Charming. The camera moves and floor 1 leaves a PC screen |
| 1:31 to 1:41 | Managers and chests, then tap bonus | **Five new things inside ten seconds**: the Welcome Chest reveal (which opens itself), Hire buttons on three floors, the Chests button, the Cards button, then the Combo bar |
| 2:14 | Quests | Nothing. There is no quests screen |
| 2:50 | Plants | Nothing on the tower. A Plants section appears inside the Cards panel, below the fold on PC |
| about 4:00 | Bumper taps | One Pip line |
| 4:54 | Garden Visitors | One Pip line, then a Golden Sprout that gives particles and no words |
| 6:58 onward | Abilities, Growth Spurt, Morning Basket, Achievements, Skills | A small lightning button for the Spurt. Nothing for the other four |

| # | Priority | Finding | How found |
|---|---|---|---|
| I1 | High | **Unlocks have no moment.** Of the first 19 unlocks, four get a line from Pip (tap bonus, bumper taps, visitors, Replant). None has a banner that names the new thing, and a new button in the bottom bar simply appears. The player is not told that something new arrived or what it is for. | played, code |
| I2 | High | **The 1:31 pile-up.** The Welcome Chest, three Hire buttons, the Chests button, the Cards button and the Combo bar all arrive within ten seconds, at the moment the player is still learning to buy levels. This is the build's one clear case of "everything at once". | played |
| I3 | High | **Seven unlocked features have nothing to open.** The rules behind them run, but there is no screen for quests, milestones, manager abilities, the Morning Basket, achievements, the skill tree or research. The player earns skill points and quest progress they cannot see or spend. | code, played |
| I4 | Medium | **Nothing shows what comes next.** The design's silhouette and one-line hint for locked features is not built. Only the next floor is teased (a veiled wall with a price), which works well and is the pattern to copy. | played |
| I5 | Medium | **The only guide is one small line.** The story quest is pinned as one line in the smallest font, under the top bar and over the top floor. Finishing a step shows "Quest done!" and does not name the reward. Pip's lines stay up after they stop being true ("meter is full" after the Spurt was pressed, "the compost heap is ready" after the Replant). | played, code |
| I6 | Medium | **The bottom bar is already full on a phone.** With five buttons a 360-wide phone drops the words and keeps icons only. At least seven more screens are due (I3) plus worlds. Without a plan for where they go, a catch-all menu like the Book that Lawson dislikes is the likely result. | played, code |
| I7 | Low | The bottom bar starts with the buy-mode button and settings. The design says it starts empty and that buy modes arrive with the first milestone (same as D4). | played |
| I8 | Low | Settings holds a "Reveal theatre" that plays every rarity's reveal. It is a test tool in the player's menu, it spoils the rarest reveals, and its eleventh button (Grailed) is cut off below the panel at the standard view. | played |

## Gameplay

| # | Priority | Finding | How found |
|---|---|---|---|
| G1 | Critical | **The Coins counter breaks and stays broken.** Proven. Load the 0:39 save and tap floor 1 quickly: the first wrong reading comes after 1.3 seconds. After 40 seconds, at rest, the Coins text is stretched 5 times wide and squashed to a third of its height, and the coin icon is 78 times wide and nearly flat (`shots/h_pop_bad.png`, `h_pop_rest.png`). It does not recover until a reload. This is Lawson's bug of 2026-11-28; the earlier fix (`6cc0ca4`) did not cure it. **Cause:** in `engine/ui.ts`, `pop()` calls `clock.killOwner()` to stop the old pop, but `Clock.update()` in `engine/tween.ts` first moves the running jobs to a local list. A pop started from inside a running job (each landing coin does this) cannot find the old pop, so both run. The old one ends and forgets the resting size, and the next pop stores a half-squashed size as the new resting size. Each round makes it worse. It happens most while taps harvest (three coins fly per harvest), so it hits in the first two minutes. Script: `scripts/h_pop2.cjs`. | played, cause from code |
| G2 | High | **A PC window shows about two floors.** 720p, 1080p, 1440p and 4K all show the same 640x360 view scaled up, and the bars take 80 of the 360. A phone held upright shows about six floors. When floor 2 opens, floor 1 leaves the screen, so from the first minute a PC player scrolls to reach floors they need to tap. About 140 pixels each side of the tower are empty. Lawson's brief puts mouse and keyboard first. | played |
| G8 | High | **Small text cannot be read on a phone.** On a phone one art pixel is one screen point, so the small font is about 5 points tall. Card names, "LV", every card's effect line, the Compost Shop's effect lines and the quest line are unreadable at arm's length (`dev/phone_close.png`). | played |
| G9 | High | **Touch targets are too small.** Buttons are 28 to 30 points tall on a phone and the close X is 24. The usual minimum for a finger is 44. | played |
| G10 | High | **Holding does not tap.** Holding a finger or the mouse on a floor for two seconds counts as one tap. Only the Space key repeats (6 a second). The design (GDD 6.1) and the roadmap ("by tap and hold alone") say holding taps, so a phone has no hold tapping at all in a game whose first priority is clicking. | played |
| G11 | High | **The top bar sits on the newest floor.** There is no solid bar behind the chips. The newest floor's name is under the level chip, its buy button is under the Gems chip, and the Combo bar and quest line cover its numbers. Phone and PC both. | played |
| G3 | High | **Pip's bubble covers the floor the player is told to tap.** On PC it hides the bottom third of floor 1, with its progress bar, during the first taps (`shots/00_pc1080_fresh.png`). | played |
| G4 | Medium | **Banners land on top of things and queue up.** "Quest done!", "New floor!" and "Not enough Coins yet" hang over the next floor's name and its Open button. Every tap on a button the player cannot afford queues one more banner, so they keep playing for seconds, also over an open panel and over a chest reveal. | played |
| G5 | Medium | **The income number counts floors nobody is harvesting.** The top bar showed +114 a second with no manager hired. The player was not earning that. | played |
| G12 | Medium | **A scroll that starts on a floor also taps it**, and taps on the roof, the entrance or the sky do nothing. The design says a tap anywhere on the tower harvests the floor that has been ready longest. | played, code |
| G13 | Medium | **Timed boosts are invisible.** After 8 hours away the Morning Dew boost doubled income with no sign on screen. The top bar has no place for active boosts. | played, code |
| G14 | Medium | **A caught Golden Sprout does not say what it gave.** Particles only. | played, code |
| G15 | Medium | **The Cards button has no badge.** Six cards had a level-up waiting and nothing outside the panel said so. Chests has a count badge. | played |
| G16 | Medium | **A phone held sideways gets a small tower** with two thirds of the screen empty. Any window under 1200x720 drops to half size all at once. | played |
| G17 | Low | **A lost save is silent.** A damaged main save loads the backup, which is right. With both damaged the game starts a new tower with no message. | played |
| G18 | Low | In a browser, a tab hidden for more than 10 seconds is paid as time away, at the lower away rate. Browser only. | played |
| G6 | Low | Pacing matches the design: level 25 at 0:31, floor 2 at 0:39, floor 3 at 1:07, Welcome Chest at 1:31, first hire at 1:41, floor 4 at 2:14, floor 5 at 2:50, floor 6 at 4:54, floor 7 at 6:58. Player level was 2 at 9:36 (design: level 3 at 7:00). One run. | played |
| G7 | Low | `pnpm check` fails on a fresh checkout until the content bundle has been built once. | played |

Save and time-away results that are right and need no change: 10 minutes away paid +417M at the test save; 8 hours and 30 days both paid the same 4 hour cap; with the clock set back 2 hours nothing was paid and nothing was lost.

## Animations and interactions

| # | Priority | Finding | How found |
|---|---|---|---|
| A1 | High | **Buying a level has almost no feedback.** Six small particles and a small pop on the level text. The button shows a bare number with no word, no count of levels and no gain. Unaffordable is flat grey, affordable is flat green. Lawson's ask of 2026-11-28, confirmed. Holding the buy button does repeat (17 levels in 2 seconds), which is good and worth showing off. | played |
| A2 | High | **The chest reveal does not own the screen.** The top bar, quest line, Pip's bubble and floor labels show through the 78% shade, and banners play over it. A chest opened from the Chests panel plays on top of the still-open panel, with the panel's "No chests yet" text behind the title and the cards (`rev/copper_real.png`). | played |
| A7 | High | **The chest is tiny.** 96x80 in a 640x360 view, so the star of the moment fills about 3% of the screen. The Legendary build-up is about 3.5 seconds of small hops in a dim scene, and the "tell" glow is a few thin lines. | played |
| A6 | High | **The first chest opens itself.** Pip says "Tap to open it", but the game opens the Welcome Chest on its own (`packages/core/src/game/game.ts`, about line 2416). The player's first chest, the one that should teach the tap, is never tapped. | played, code |
| A11 | High | **The first Replant is flat.** The tower resets in one frame with a small ring and three banners ("Level 4!", "Level 5!", "+519 Compost"). No scene, no summary of what was gained, for the moment the whole first session builds toward (`late.png`). | played |
| A8 | Medium | **Cards arrive one by one with a flat flip and there is no end screen.** A Copper Chest takes about 10 seconds, and the player never sees all the cards together or what each one changed. No way to speed through a stack of chests. | played |
| A12 | Medium | **An active Growth Spurt looks like nothing.** For its 20 seconds the tower looks the same and the Spurt button turns grey, which reads as switched off. It is a 40x30 icon in a corner. The income number is the only sign. | played |
| A3 | Medium | **Floor labels sit on the art.** Name, level and rate are bare outlined text over workers and props. The gold "Lv" is hard to read on light walls. At a milestone the words overlap the "Tap!" hint and the floor's name. | played |
| A4 | Medium | **Panels and bars are plain.** The bottom bar is a flat brown strip. The Chests panel is one row on a large empty parchment. The Cards panel is a fixed 360 wide on any PC screen with the Plants section below the fold. Lawson asked for highly decorated UI. | played |
| A5 | Medium | **Working is a two-pose flip.** Workers do walk, blink and cheer, but work itself flips between two poses about twice a second with nothing in between, and a manager flips between standing and one work pose. A worker carrying something alternates one carry pose with the plain walk frames, which reads as a flicker. Only the hemp patch (floor 3) grows its crop through a cycle; the other floors' plants do not change. | code |
| A9 | Low | The effect line on a revealed card is in the smallest font, so the player cannot read what the card does at the moment they win it. | played |
| A10 | Low | Level-up banners after a Replant stack ("Level 4!", "Level 5!") while the player level jumps from 3 to 7. | played |

## Design (the built game against the design documents)

| # | Priority | Finding | How found |
|---|---|---|---|
| D1 | High | **The chest screen shows no odds and no pity counters.** GDD 8.3 rules 5 and 8 ask for both, and Lawson's brief asks for shown odds. | code, played |
| D7 | High | **The Replant panel leaves out the reason to Replant.** It shows "+N Compost" but not the "(+X% profit)" the design asks for, and before it unlocks there is no progress bar toward 440 Compost (GDD 12.1). The player cannot tell how close they are or what they would gain. | played |
| D8 | High | **The slice plays past its own edge.** The rules unlock abilities, achievements, skills, quests, the Morning Basket and research, and the client has screens only for chests, cards, Replant with the Compost Shop, and settings (same as I3). | code, played |
| D2 | Medium | Quests unlock at floor 4 and there is no quests panel, only the one pinned line. | code, played |
| D3 | Medium | Manager abilities have no buttons (already in the slice's own handoff). | code |
| D9 | Medium | Tapping rules of GDD 6.1 are partly built: no hold to tap, no tap anywhere on the tower (same as G10 and G12). | played, code |
| D4 | Low | The bottom bar starts with the buy-mode button and settings. GDD 16 says it starts empty, and GDD 5.6 says buy modes appear after the first milestone. | played |
| D5 | Low | The Combo meter is one plain bar. GDD 6.3 asks for 10 segments. | code, played |
| D6 | Low | Time away is measured from the device clock alone (`main.ts`). The clock rules of GDD 15.2 are not built, though the simple cases tested behave safely. | code, played |

Hemp guardrails, family-friendly tone and the fixed art style: nothing in the built game breaks them.

## Good, and worth keeping

- The first minute teaches itself with no reading.
- The construction scene when a floor opens.
- The art holds together, and the upper floors (Ropewalk, Soap Workshop, HQ) are the best looking.
- The rarity card frames, the gold rays, the colour flood and the blackout on the rarest reveals.
- The numbers follow the design closely, and the time-away rules fail safe.
- The veiled next floor with its price is a clear, inviting tease.

## Art PR #17: checked and merged

Merged to main on 2026-11-29 (merge `92154a8`). It had grown from the ten art-audit fixes to also carry the cleaned Batch 4 Part 1 sprites (271 files). Checked:

- The floor 4 potter is clean-shaven in all nine frames and keeps his cap, apron and poses.
- All 860 sprites use only master colours, have hard edges, and match the sizes in their names. Every sprite a data file names exists (the only missing names are the raw source pictures, as before).
- The 24 new Loomington workers and managers and Mayor Thyme's four crowning frames are on style and inside the hemp and likeness rules.
- The data files the game reads keep the keys it uses, and PR #9 merges with the new main without conflicts.

One note for the art thread, not a blocker: several Loomington workers are slimmer than the chunky World 1 cast.

**Next for the build thread:** merge main into PR #9 before PR #9 merges, because GitHub Pages is on.

## Handoff

**Done**
- The full audit above. PR #17 checked and merged. Later the same day this thread also checked and merged balance PR #18, art PR #20 (the rest of Batch 4) and design PR #22 (design 0.6); the notes on each are in its merge commit.

**In progress**
- Nothing.

**Next**
1. Done the same day: the second pass checked this audit against the roadmap and designed the progression as design 0.6 (`docs/design/ARRIVALS.md`, PR #22, merged). Its file `SECOND_PASS_2026-11-29.md`, next to this one, corrects a few of the fixes proposed here and holds the one ordered work list for the build (its section 5).
2. The Phase 1 build thread works from that list. G1 is a small, proven fix and goes first.
3. Listen to the sound once a build runs on a real device, and try a real phone in the hand.

**Open questions**
- None for Lawson.

**Where the working files are** (in the project files, folder `audit/game-2026-11-29/`)
- `scripts/`: the Playwright play scripts. Run with `NODE_PATH=/opt/node22/lib/node_modules node <script>` against `npx vite preview --port 4173` in `packages/game`. The scratch folder path inside `lib.cjs` must be changed to the new session's. `h_pop2.cjs` reproduces G1, `f_touch.cjs` is the touch test, `i_save.cjs` the save tests, `e_devices.cjs` the screen sizes, `d_reveal.cjs` the reveal study, `g_late.cjs` the late game.
- `saves/`: browser saves at 0:39, 2:35, 9:36 (seven floors) and just after the first Replant.
- `shots/`, `rev/`, `dev/`: the screenshots and contact sheets named above.
