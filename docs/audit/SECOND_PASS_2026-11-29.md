# Second pass: the game audit against the roadmap, with the work list

Finished 2026-11-29 by the thread "Design gradual unlocks and fixes". Lawson asked on 2026-11-29:

> When the initial audit is finished, run a new sub-agent under Fable 5.2 with extra effort that audits that against the current roadmap and adds any new creative ideas/fixes.

> Such as a "tutorial" with slow progression unlocks, so not everything is thrown at the player at once. Opening a boring small "Book" button that holds so many confusion options leaves you not knowing where to start - so maybe its worth having an agent look into working everything into a good balance of progression, minimizing complication and maximizing fun, creativity, animations, satisfying rewarding unlocks, etc.

> They do not need ot and should not all unlock after the tutorial - I just mean gradual unlocks,that are gradiently introducied via tutorial indicators and explanations.

This file checks the first-pass game audit (`GAME_AUDIT_2026-11-29.md`, PR #19) against [ROADMAP.md](../design/ROADMAP.md), the design documents and the slice's code (PR #9 at `60d21bf`). The design that answers Lawson's two follow-ups is [ARRIVALS.md](../design/ARRIVALS.md), design version 0.6. **Section 5 is the one ordered work list for the Phase 1 build thread.** No game code was changed by this pass, and no number of design 0.4 was changed.

How each finding was found: **code** (read in the slice's source), **docs** (read in the design), **log** (read in the first audit's own saves and logs). Nothing here was played again. Where a finding needs a played check, it says so.

## 1. In short

1. **The first audit is sound.** Its proven bug (G1) is real: the cause it names is in the code exactly as described. Its ten items are the right ten for the first ten minutes.
2. **It stops at the first Replant, and the roadmap's worst pile-ups come after it.** The design had about twenty introductions on days 1 and 2, several of them on the same minute (S3). The roadmap's answer was one line in Phase 4.
3. **The "Book" was coming in our own plan.** The build has no Book button, as the audit says. The design did have its parts on the way: a Codex screen, a Milestones panel, a Quests panel, and shops and trees that open as long flat lists (S5, W1).
4. **Three of the audit's fixes would break a locked art rule if done the plain way** (W3, W4, W5). Each has a way through that keeps the rule's purpose.
5. **The answer is a system, not a pass.** ARRIVALS.md makes onboarding a Phase 1 foundation: every feature is earned by the rules as before and arrives on screen one at a time, with the same short ritual, a home on a bar of at most five tabs, and one guide.

## 2. What the first audit missed

| # | Priority | Finding | How found |
|---|---|---|---|
| S1 | High | **Tutorial state lives outside the save, and Reset does not clear it.** Pip's "seen" lines are in a separate browser key (`sprout-tower.pip`, `scene/pip.ts`). `wipeSave()` in `app/save.ts` removes only the save and its backup. After a Reset, or on a second save in the same browser, Pip never speaks again. An export carries no tutorial state at all. Needs one played check | code |
| S2 | High | **The story chain can park, and the player level parks with it.** Story steps run strictly in order. The first audit's own log shows the player at level 1 at 5:43 with the story still on step 9, "fill the Combo meter". Without hold-to-tap that step is hard on a phone, and every story reward behind it waits, XP included. That is the likely cause of "level 2 at 9:36" (design: level 3 at 7:00), which the audit passed over as "one run" (G6). Every level-gated unlock (Bumper taps, the skill tree, events, fishing) then comes late. Measure levels by time in a hand-played first hour once hold-to-tap works | log, code |
| S3 | High | **The audit covers the first ten minutes and the first Replant. The plan piles up worse later.** By the design as it stood: the first Replant opened the Compost Shop (8 items), Research (48 projects) and Floor Improvements on the same tap. The first return showed the Welcome Back screen, Morning Dew, the Garden Diary and the Morning Basket together. Player levels 12, 14 and 16 brought weekend events, Fishing and the Season Almanac within about an hour of play. The Loomington ticket brought eight floors, Customers, World Mastery and weekly quests at once. The first Festival brought the Ribbon Shop (14 items), the Heirloom Pick, the Boutique, the Auto-Gardener and the first crowning. An active player would have met about twenty new systems on days 1 and 2, against EXPANSION 13's own line "One new thing per session at most in the first week" | docs |
| S4 | High | **The roadmap puts onboarding in Phase 4,** as one bullet: "An onboarding pass so every unlock arrives alone, with a story beat and one line from Pip." Phase 1's "Done when" has no onboarding test. Systems built in Phase 2 would each bolt on their own button, and Phase 4 would have to untangle them | docs |
| S5 | High | **Long flat lists are the "Book" inside a screen.** The Compost Shop opens with 8 items, the Ribbon Shop with 14, the skill tree with 30 nodes (72 later) and Research with 48 projects. Nothing in the design said where to start in any of them. The UI art already holds a `sprout_book` icon, and GDD 11.5 planned a Codex screen | docs |
| S6 | Medium | **Rewards are paid with no moment.** The core pays daily goals, weekly goals and achievements the instant they complete (`checkQuests` and the achievement check in `game.ts`). The player gets Gems, XP and chests they did not see arrive. When the Achievements feature unlocks at floor 9, a batch is paid at once in silence | code |
| S7 | Medium | **Three more chests open themselves.** The audit found the Welcome Chest (A6). Hiring Crates (`openHiringCrate`) and the first seed packet (`giveReward`, `chest.seed_packet`) do the same. The player's first four chests are never tapped | code |
| S8 | Medium | **The Morning Basket "appears" empty.** It unlocks at 15 minutes of play, and its first crate is ready four hours later (`BASKET_HOURS`). A new widget with nothing in it, in the busiest quarter hour of the first session | code, docs |
| S9 | Medium | **Research opens with nothing the player can afford.** Insight starts at zero at the first Replant, and the cheapest project costs 50, about an hour at the first Replant's record. Story step 24, "start a research project", is next in the chain, so the guide points at a wait and steps 25 and 26 queue behind it. Flagged, not changed (ARRIVALS 11.2) | docs, code |
| S10 | Medium | **No sound is planned for unlocks.** The sound plan is still owed from Phase 0, the audit could not hear the build, and EXPANSION 15.5 lists reveal sounds only | docs |
| S11 | Medium | **Accessibility of the tutorial signs is undefined.** Reduce motion is specified for reveals only. Badges would have been colour only | docs |
| S12 | Low | **The audit's list is ranked by harm, not by build order.** Several fixes depend on others (the chest stage on the screen zones, the Goals page on collectable rewards). Section 5 orders them | |

## 3. Where the first audit needs correcting, or a different fix

| # | Audit item | Correction |
|---|---|---|
| W1 | "There is no Book button in this build" | True for the build. The plan had its parts coming (S5). ARRIVALS 3.7 folds the Codex, the Milestones panel, the Chests panel, the Quests panel and the Events screen into things the player already uses |
| W2 | I7, D4: buy modes should arrive at the first milestone, as GDD 5.6 says | The design moves instead. At 0:35 the player has one floor and has just learned to buy a level. The buy dial now arrives when a second floor has reached level 25, and holding the level button repeats from the first second (ARRIVALS 3.3) |
| W3 | A7: "the chest is tiny" | Scaling the chest sprite breaks style bible section 3 (every pixel on screen is the same size). The fix is a whole-screen push-in to 2× on a stage backdrop: the whole view zooms by a whole number, so the rule holds (ARRIVALS 9.2) |
| W4 | G2: a PC window shows two floors | The 640×360 view at 3× is a locked decision of the tech plan and the style bible. The fix is a taller view on a screen 1080 tall or more: at least 540 art pixels at a whole-number scale (2× at 1080p), with the bar docked in the right column, which shows about 4.3 floors. Smaller windows keep today's rule, because no whole-number scale gives them more. Sprites then draw at 2× on a 1080p screen, which the Art Director must accept in the bible, and docs/tech/03 and 08 follow (ARRIVALS 3.1, 12.1 and 12.3) |
| W5 | G8, G9: text and targets too small on a phone | The bible's button sizes (16 to 24 tall) are mouse sizes. Touch gets its own floor: capital height 7 art pixels, targets 44 by 44 points, a bar 48 tall. A bible change as well |
| W6 | I3, D8: seven unlocked features have no screen | Building all seven is outside Phase 1's scope. Five get a small home in the slice because the first session needs them (goals, milestones, abilities, trophies, the Morning Basket). The skill tree and Research are **fenced**: they do not arrive in this build and what they would give waits (ARRIVALS 10) |
| W7 | G5: the income number counts floors nobody harvests | A gap in the definition, not only in the build. The rate on the Coins chip is what the managed floors earn, and it first appears with the first hire (ARRIVALS 3.4) |
| W8 | The ranking puts arrivals sixth of ten | With Lawson's two follow-ups it is the centre of the next stretch of work. G1 stays first |
| W9 | I2 calls the 1:31 pile-up "the build's one clear case" | It is the design's. GDD 16 rows 5 and 6 and CONTENT 2.3 put the Welcome Chest, three Hire buttons, two panels and the Combo on the same ten seconds. ARRIVALS section 7 turns them into one chain of single actions over about 45 seconds |
| W10 | A8: "no way to speed through a stack of chests" | The rules exist and are not built: style bible section 19 and EXPANSION 4.1 rules 3 and 8 (the first of each tier in full, then quick reveals, and skipping). ARRIVALS 9.2 adds "Next chest", "Open all" and an end screen |
| W11 | A5: working is a two-pose flip | The frames are fixed art. The fix that needs no new art is in code: a squash and a bob between the two poses and a tool arc. More frames are an optional art ask |

## 4. Where the audit and the roadmap disagree

| # | Roadmap | What follows |
|---|---|---|
| R1 | Phase 1 is done when "the slice plays the same on a phone and a PC", "by tap and hold alone" | By the audit's items 2 and 3 the slice is not done by its own test. Those two items are Phase 1 exit work, not polish |
| R2 | Onboarding is a Phase 4 pass | Moved: the arrivals framework is a Phase 1 foundation, and every Phase 2 step ships with its arrival. Phase 4 keeps a tuning pass |
| R3 | "The odds on screen are the odds in the data" is a check of the long game only | GDD 8.3 asks for odds and pity counters from the first chest. D1 is Phase 1 work, and the check moves up |
| R4 | The reveal theatre is a debug tool (foundation 3) | The build put it in the player's Settings (I8). The roadmap is right |
| R5 | Reset layers are a list (foundation 6) | True for the rules. Each layer also needs its own ceremony scene, which `moment()` alone does not cover (A11). The Replant ceremony is designed in ARRIVALS 9.3, and the others follow its pattern when built |
| R6 | "Too much at once: one new thing at a time. The first hour gains only Golden Sprout tiers and Floor Improvements" | The rule had no mechanism. The arrival queue is the mechanism. Floor Improvements move to the second Replant, so the first hour gains only Golden Sprout tiers |
| R7 | Art: "Batches 5 to 8: the rest of the four launch worlds" | Out of date. The art thread's new plan (PR #21) gives Batches 5 to 8 to the design 0.5 features and moves the later worlds to Batches 9 to 12. The arrivals kit (ARRIVALS 12.3) is new and small |
| R8 | The sound plan is listed as an Audio Director to-do | It is still owed from Phase 0, and it now needs the arrival sounds (ARRIVALS 12.5) |

## 5. The work list for the Phase 1 build thread

One list, in build order. Steps 1 to 5 are the first audit's top five, which the build thread is already fixing. The list proper starts at step 6. Every step names the findings it closes and how to tell it is done. Section numbers without a file name are ARRIVALS.md.

### Steps 1 to 5: already in work, with notes

These notes were sent to the build thread on 2026-11-29. They change how five fixes are done, not whether.

| Step | Audit item | Note |
|---|---|---|
| 1 | G1, the Coins counter | Fix `Clock.killOwner` so it also reaches jobs that `update()` has moved to its local list, and make `pop()` keep one resting size per target for good. Add a test that pops from inside a running job |
| 2 | G8, G9, G10, a phone | Touch sizes as W5. One gesture rule for the tower: a press that moves less than 8 pixels in 150 ms is a tap, a press held still taps at `HOLD_RATE`, and a press that moves scrolls and never taps (also closes G12). A tap anywhere on the tower harvests the floor that has been ready longest |
| 3 | G2, G11, a PC | The taller view as W4, by the formula and table of section 3.1, with its numbers kept as data until the Art Director and the tech plan settle them. The screen zones of section 3.1. The top bar becomes a solid strip |
| 4 | A1, A4, buying | Section 9.1. Leave the bottom bar and the Chests panel plain for now: steps 10 and 12 replace both |
| 5 | A2, A6 to A10, D1, the chest | Section 9.2: the stage with a whole-screen push-in (W3), odds and pity on the stage, tap to open, the end screen. The Welcome Chest, Hiring Crates and the seed packet become chests the player opens (S7), with the simulator opening them at once so its runs do not move |

### Step 6: small fixes that later steps stand on

- Move Pip's seen lines into the save, bump the save version, and read the old browser key once on load. Reset clears them. (S1)
- One toast lane: a toast for the same thing replaces the last, a button the player cannot afford shakes and raises no toast, and no toast plays over a panel or a reveal. (G4)
- A message when both the save and its backup are damaged. (G17)
- `pnpm check` passes on a fresh checkout. (G7)
- The reveal theatre moves behind the debug bridge. (I8)

**Done when:** a Reset makes Pip greet the player again, and a test covers the old key's one-time read.

### Step 7: floor signs and the goal lane

- Each floor gets a hanging sign plate for its name, level and rate, so no label sits on the art. The milestone ring is on the level badge. (A3)
- The goal lane under the top bar holds the guide and the toasts. Pip's bubble opens away from what the arrow points at. The camera keeps the newest floor clear of the top bar and the goal lane. (G3, G11)

**Done when:** screenshots at the audit's nine screen sizes show no text on text and nothing over the newest floor.

### Step 8: rewards wait to be collected (core)

- Daily goals, weekly goals and trophies keep their rewards until a collect command. Story steps still pay at once. (S6, section 5 rule 10)
- An option, on for the simulator, collects at once.

**Done when:** the simulator's accepted run for design 0.4 reproduces exactly with the option on, and a test shows a finished daily goal holding its reward.

### Step 9: the arrivals framework

- `tables/arrivals.yaml`: id, the unlock it follows, form (full, short, chain), home, the "with a gift" condition, Pip's line, the try-it action, the moment tier, the order, and the build it ships in. No arrival is written in code. (section 12.1)
- The arrival director: the queue and its timers (section 5), the four beats (section 4.1), the short form (4.2), the rules of 4.3, and state in the save.
- The six indicators (section 4.5), Reduce motion (4.4) and key caps on PC.
- The fence and its test (section 10): a test fails if a feature can be earned in this build and has neither a home nor a fence.

Placeholder art is fine: the seed, the shoot and the leaf burst can be drawn in code until the arrivals kit arrives.

**Done when:** a scripted first session never shows two arrivals at once, arrivals survive a reload and an export and import, and a new save plays them again. (I1, I4, S11)

### Step 10: the bar, the chips and the edges

- The bar starts empty. Tabs arrive: Cards, Goals, then the Replant Seedling. Settings is a gear in the top bar. (I6, I7, D4)
- The chest pile on the left edge replaces the Chests button and panel. (A4)
- The buy dial arrives when a second floor has reached level 25. (W2)
- A chip flies in the first time its currency is earned. The Coins rate appears with the first hire and shows managed income. The Boost badge shows every timed boost. Each chip is a door (section 3.4). (G5, G13)
- Gold numbers and green dots on tabs. (G15)

**Done when:** a new save shows nothing on screen but the tower, Pip and the gear, and a test holds the bar to five tabs and each tab to four pages.

### Step 11: the Goal card

Section 6.1: the story step in plain words with its reward and what it unlocks, a tap that points at the place, a flip to "Done" with the reward flying to its chip, a coaching line after 90 seconds on a skill step, and Pip's lines tied to the state they describe. (I5)

**Done when:** no step ends with "Quest done!" alone, and no line of Pip's stays up after it stops being true.

### Step 12: the first session, staged

Rows 1 to 20 of section 7, each as a row of `arrivals.yaml`, with Pip's lines from Appendix D:

- The manager chain: the Welcome Chest tapped open, Hire on floor 1 only, then the Cards tab. (I2, W9)
- The Combo meter in ten segments. (D5)
- Plants with the planter picker on the tower.
- The level badge and the first Bumper tap, with a hit-pause.
- The Gem Shop behind the Gems chip, with odds. (D1)
- The Goals tab on the Today page, arriving with a finished daily goal to collect. (D2)
- The Golden Sprout says what it gave. (G14)
- The ability strip with Tea Break. (D3)
- The Growth Spurt ring, and the Spurt's look (section 9.4). (A12)
- The Trophies page, arriving with the first trophies to collect.
- The floor sheet behind each floor's sign, with the milestone ladder.
- Welcome Back as one card (section 9.6), and the Morning Basket beside the pile when the first basket is full. (S8)

**Done when:** the scripted first session matches section 7's order, with every arrival's line and arrow on a phone and on a PC.

### Step 13: the fence and Start here

- Fence the Learn tab (row 21) and everything in section 8 except Welcome Back, the Boost badge and the Morning Basket. Skill Points bank. A story step that needs a fenced feature is skipped. (I3, D8, W6)
- The Start-here pattern (section 6.2) on the Compost Shop and the Cards pages. (S5)

**Done when:** the home-or-fenced test of step 9 passes for every unlock row.

### Step 14: the first Replant, as the finale

- The Replant Seedling: the compost heap piles up on the bar toward 440, and its sheet says what a Replant gives. (D7)
- The ceremony of section 9.3, the summary card, "Season 2" on the roof sign, and level-ups as one banner. (A11, A10)
- The Compost Shop as the second step of the chain, with Rich Soil as Pip's pick.
- The slice's last card: a friendly end of the preview (section 9.8).

**Done when:** a first-time player can say what the Replant gave them from the screen alone. This is the step to show Lawson.

### Step 15: polish

- In-betweens in code for the two-pose work cycle. (A5, W11)
- A phone held sideways uses the PC layout. (G16)
- A hidden browser tab is not paid as time away under a minute. (G18)
- The clock rules of GDD 15.2. (D6)
- The effect line on a revealed card in a readable size. (A9)
- A buzz on phones for a Bumper tap, a milestone and a chest (section 9.8).

### Step 16: sound hooks

Named sound events for every arrival beat, the eight-note buying scale, the chest's taps and the Replant ceremony (section 12.5), played with the placeholder tones until the sound plan delivers.

### Step 17: checks before the slice is called done

1. The six QA checks of section 12.6.
2. A hand-played first hour with the player level logged by time (S2), on a phone and on a PC.
3. The screenshot tour with every arrival, on a phone and on a PC.
4. The roadmap's Phase 1 test as revised: the same on a phone and a PC by tap and hold alone, arrivals for every feature in the slice, and the fence.

**After the slice.** The entrance props of section 9.7 wait for their art. The Learn tab and section 8 are built with their systems in Phase 2, each with its arrival.

## 6. What the other threads owe

| Who | What |
|---|---|
| Fresh-eyes reviewer | Audit design 0.6 (this PR) before it merges, as for every design version |
| Art Director | Update style bible sections 3 and 16 (W3, W4, W5). The arrivals kit of ARRIVALS 12.3, about one small batch. PR #21's batch order was checked against the unlock order by this thread |
| Audio Director | The sound plan, still owed from Phase 0, now with the arrival sounds of ARRIVALS 12.5 |
| Balance simulator | Nothing to rerun now. Confirm that collecting at once and opening special chests at once leave the accepted run identical. The flags of ARRIVALS 11.2 when their systems are built |
| Writer | Pip's line for every arrival, the "?" notes, each manager's first-hire line, and plain words for every shop item |
| Game Designer | Fold the audit's notes on 0.6 in. Write each later arrival row when its system is built |

## 7. New ideas added by this pass

All are designed in ARRIVALS.md. The short list, for whoever reads only this file:

1. **Earned and arrived:** the rules run when earned, and the screen waits for a calm moment. The economy does not move.
2. **The seed toss:** every new button grows from a seed Pip tosses from the thing that earned it.
3. **Arrive with a gift:** a new screen arrives when it has something to collect.
4. **Five doors:** at most five tabs, four pages each, and no menu of menus.
5. **Every number is a door:** tap a currency to open where it is earned and spent.
6. **The Goal card and the Seedling:** one guide and one teaser.
7. **Start here:** one marked pick and at most three bright items on a first visit to any list.
8. **The chest pile and the chest stage,** with tap to open, odds first and an end screen.
9. **Buying as planting:** Coins fly into the floor, and held buys play a rising scale.
10. **The season turns:** the Replant as dusk, night and dawn, with "Season 2" on the roof.
11. **The Growth Spurt as bright noon,** with speed lines and a draining ring.
12. **The entrance fills up** with a prop for every door the player has opened.
13. **The fence:** nothing is earned in a build that has no home for it.

## 8. Handoff

**Done**
- This file, and design 0.6: ARRIVALS.md with the matching edits in GDD, EXPANSION, CONTENT, ROADMAP, CHANGES part D and AUDIT section 13.
- Notes on the audit's items 1 to 5, sent to the Phase 1 build thread.
- Art PR #21 (the batch plan for design 0.5, Batch 5 and style bible v1.9) checked against the order features arrive, and merged. Its batch order needs no change.
- The Phase 1 build thread has the pointer to section 5, and the art thread has the arrivals kit list and the style bible asks.

**In progress**
- Nothing.

**Next**
1. Design 0.6 passed its fresh-eyes audit and merged on 2026-11-29 (PR #22). Its seven notes are folded in (CHANGES D.5).
2. The Phase 1 build thread takes section 5 from step 6.
3. The Art Director updates the bible and fits the arrivals kit into a batch.

**Open questions**
- None for Lawson. The seven flags of ARRIVALS 11.2 wait for the simulator or a playtest.
- One played check is owed for S1 (Pip after a Reset) and one for S2 (levels by time).
