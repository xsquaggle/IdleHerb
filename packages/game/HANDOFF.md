# Game client handoff (Phase 1 vertical slice)

Last updated 2026-11-29, 22:05 UTC, by the Phase 1 build thread. Branch `claude/project-thread-da91tw`.

## PAUSED 2026-11-29 22:03 UTC (Lawson: "Pause all work.")

Work on the game audit's fix-first list (`docs/audit/GAME_AUDIT_2026-11-29.md`, items 1 to 5) stopped mid-way. Everything below is committed and pushed. `pnpm check` and `pnpm test` (80 tests) pass on it. Nothing has been republished: the Artifact still shows the 2026-11-28 build.

### Done in this pass

1. **Coins counter (G1):** fixed for good in `engine/tween.ts` (a job can now stop a job of the same frame) and `pop()` in `engine/ui.ts`. The audit's 40-second tap test ends at rest.
2. **Phone (G8, G9, G10, G12):**
   - Fonts: Jersey 10 at its one crisp size (18.66 px, capitals 10) for `F.big` and `F.body`; Galmuri9 at 10 px (capitals 7, OFL, subset in `src/assets/fonts`, made by `tools/fonts/subset_galmuri.sh`) as `F.mid`, the smallest text. `F.small` is gone.
   - Buttons pad their touch area to `MIN_HIT` 44 (`ButtonOpts.pad` sets it by hand). Bottom bar buttons are 36 tall.
   - The gesture rule in `main.ts`: lifted inside 150 ms and 8 px is one tap; held still 150 ms taps at `HOLD_RATE` and locks scrolling for that touch; moved 8 px first is a scroll and never taps; a tap off a floor harvests the floor ready longest.
3. **PC (G2, G11, G3):** `engine/resolution.ts` gives 1080p a 960x540 view at 2x (1440p 1280x720, 4K 960x540 at 4x), 2x with a shorter view under 1080 tall. `scene/hud.ts` is rewritten: a tall view has a solid board on top with quest and Combo strips under it; a wide view has two columns beside the tower (Coins, level, Gems, quest, Pip on the left; Combo and Spurt on the right) and no top bar. `hud.band()` gives the tower its part of the screen. The camera starts with the shutter near the top and the open floors under it (`tower.showTop()`).
4. **Buy feel and decoration (A1, A3, A4):** new button look (stepped corners, bevel, gloss, shadow), a glint on pressable buttons, a hop when one becomes pressable, and a locked button fills as Coins come in. Each floor has a wooden name sign, a level chip with a milestone bar, and a pay chip. The buy button says "+N Levels" over the price. Buying makes the button and level hop, "+N" and the pay gain rise, the chip flash, leaves fly, workers cheer, and the sound climbs while held. Windows fit their content and have brass corners.
5. **Chest reveal (A2, A6, A7, A9):** `scene/reveal.ts` has an opaque theatre stage pushed in 2x to 4x for Arrive to Burst and pulled back to 1x for the Show. The Welcome Chest, Hiring Crate and seed packet land and wait for the player's tap (client side: the core has already granted the cards, so the simulator is untouched). Banners wait behind a reveal.

### In progress when paused

- The touch test (`f_touch.cjs` from the audit's scripts) passes for hold (13 taps in 2 s), quick taps, tap on the entrance and hold-to-buy. Its drag case reads as a hold only because the test tool sends touch moves about 250 ms apart; check a real drag on a phone.
- Screens checked by screenshot: phone 390x844, PC 720p and 1080p, Lawson's 1256x928 window, phone sideways. Not yet checked: Settings panel, the card detail view, a Spurt running, the wide view with Combo and Spurt both on, iPad.

### Next

1. Art Director's notes (style bible v2.0, PR #24), not yet applied: the push-in move takes at most 0.2 s and is a cut with Reduce motion (it is 0.3 s now); buttons drawn 32 or 40 tall (floor buy is 38, hire 30, panel buttons 28 to 30); bottom bar 48 tall (46 now); badges never red (the chest count badge is red).
2. View and bar sizes as data (`VIEW_TALL_FROM`, `VIEW_TALL_HEIGHT`, `BAR_DOCK_FROM`, bar heights): today they are constants in `resolution.ts` and `hud.ts`. Then bring `docs/tech/03` and `08` in line.
3. Merge `main` into this branch (it has PRs #18 to #24) before anything goes public.
4. Republish the Artifact: `pnpm build:single`, the artifact-page script, publish to the same link.
5. Then the second-pass list from step 6 (`docs/audit/SECOND_PASS_2026-11-29.md`, section 5; design in `docs/design/ARRIVALS.md`).

### Open questions

- None for Lawson. For the design thread: my scale rule keeps 2x down to a 1200-wide window (theirs divides by 640); small windows under 1200x720 fall to 1x.

## What this is

The playable game: `packages/game` (PixiJS 8 client on the shared `@sprout/core` economy) and `apps/desktop` (the Electron shell for Windows). Design 0.4 numbers, frozen by the balance simulator (PR #6). Art from `art/` (PR #2).

## How to run

| Command | Does |
|---|---|
| `pnpm install` | Installs everything |
| `pnpm dev` | Bundles content and runs the game in a browser with hot reload (port 5173) |
| `pnpm check` / `pnpm test` | Type check / unit tests |
| `pnpm build:web` | The web build in `packages/game/dist` (the phone preview, published by `preview.yml` on merge to main) |
| `pnpm build:single` | One self-contained page in `packages/game/dist-single/index.html`, art and fonts inlined (the Windows app ships it) |
| `node packages/game/scripts/artifact-page.mjs <out.html>` | Turns the one-file build into a claude.ai Artifact page body |
| `pnpm build:desktop` | One-file build, then the Windows installer and portable .exe (needs Windows; CI does it) |
| `cd apps/desktop && npx electron-builder --linux dir && xvfb-run -a node smoke.cjs release/linux-unpacked/sprout-tower` | Packages the shell for Linux and runs the smoke test, to check shell changes in a cloud session |

The private playable link for Lawson is the Artifact https://claude.ai/artifact/BoVfSTfN5PwMWVvqmJBmhh. Republish to the same link after changes: `pnpm build:single`, then the artifact-page script into the same output file, then publish that file again.

Debug bridge in the browser console: `__sprout.game` (the core), `__sprout.give(coins)`, `__sprout.skipReveals()`, `__sprout.save()`.

## Done

- Tower with the entrance, floors 1 to 10 of Thymeford as they open, roof, drag and wheel scrolling with inertia; the backdrop at golden hour.
- Floors: tap to harvest, crop growth in five stages, workers walk, work, carry and cheer, buy levels (x1, x10, Next, Max, hold to repeat), milestones, hiring the floor's manager, construction when a floor opens.
- HUD: Coins with rolling count and rate, player level and XP, Gems, Combo meter and Growth Spurt after they unlock, the quest pin, bottom bar (buy mode, chests, cards, Replant, settings).
- Chests and the reveal ladder (Arrive, Build, Tell, Burst, Show) scaled by rarity, the Cards panel (level up, plant on a floor), Replant with the Compost Shop, settings (sound, reduce motion, two-tap reset), Welcome Back with time-away earnings, Pip's lines, visitors to catch.
- Phone portrait and landscape and PC windows, whole-pixel scaling, safe areas for notches.
- Saves: localStorage in browsers; files in the Windows app (temp file, flush, read-back, atomic rename, backup) in `%APPDATA%\Sprout Tower\saves\main\` or `SproutTowerData\` beside the portable .exe.
- Windows app: one locked-down window (no menus, navigation, new windows or network), single instance, full speed in the background, F11 full screen, app icon from Pip.
- Design 0.5 foundations (EXPANSION 15.1, all seven):
  - Eleven tiers are one table (`tables/tiers.yaml`); a test fails if any source quotes a tier id. Rules that single out a tier name it in `tuning.yaml`.
  - Cards carry `nativeTier`, and the save an optional raised `tier` (`cardTier`, `tierUps`).
  - One reveal player takes (tier, form); Settings, Reveal theatre plays all eleven in either form. Tiers without art borrow the nearest lower art plus a colour band.
  - One `moment(tier, place, form)` effect, with `tables/moments.yaml` naming each event's tier.
  - Chests by tier 1 to 11 (Prism, Sunburst, Eclipse, Pearl, Grail added) with fixed extras as data; card slots capped at `CHEST_CARD_TOP`.
  - Reset layers as a list (`tables/resets/layers.yaml`): Replant and Festival are rows walked by one reset path; New Generation and Big Bloom are rows not enabled yet. One `reset` event and a general `reset` command.
  - Counted taps are a flag on the input source (`tower`, `key`, `field`).
  - Design 0.4's numbers are unchanged: the simulator's 14-day active and 10-day idle runs are identical before and after.
- Tech docs 02, 03, 04, 08, 09 and TECH_PLAN brought in line with design 0.5, the built tables and phone and PC (the 0.5 audit's four places and the PR #5 review's wording list).
- Workflows: `ci.yml` (check, tests, web build), `desktop.yml` (Windows installer and portable .exe, smoke test, checksums, uploaded to each run as "SproutTower-Windows"), `preview.yml` (now the real game).

## In progress

Nothing. PR #12 (design 0.4 in the tables, Auto-Gardener switches per floor) is merged in: the bundle loads the plain tables, and the simulator's 14-day active and 10-day idle runs are identical to PR #12's own. A Windows smoke run failed once at the second launch (the game did not start within 60 s) on a commit that changed no game code; the same test passes here on the Linux build, and the smoke test now prints the page state, the page console and the shell's output, with a screenshot, if a launch stalls again.

Lawson's playtest notes of 2026-11-28 (screenshot with circles, 10:35 AM ET). Fixed the same day, usage near the limit:
- The Coins counter widened and garbled as coins landed: interrupted `pop()` calls kept the squashed scale as their new base. Fixed in `engine/ui.ts`.
- Unreadable blocky text: Jersey 10 only lands on whole pixels at 20 px, so body text now draws at 20 px, and the floor stats line uses it with an outline.

## Next

0. **The decorated, rewarding UI rework (Lawson's ask, next session, Fable).** Lawson: "Some text ... looks too plain, flat out. The UI needs to be highly decorated and feel more rewarding and more useful when you're spending money and buying upgrades." They circled the plain grey and green buy buttons and the floor name label. Scope:
   - Buy and hire buttons: framed wood and brass, a coin icon, "Level up" with the levels it buys (x1, x10, Max), the gain it adds (+income), a shine sweep and glow when affordable, a clear locked look when not.
   - Purchase feel: coin burst from the button to the floor, number pop of the new income, a small sound sting, a milestone bar that fills toward the next x2.
   - Floor name on a hanging wooden sign or banner instead of bare outlined text; level as a badge.
   - The Coins chip framed with ornaments and the per-second rate in its own pill; the quest card on a parchment scroll with a reward shown.
   - The "Lv" gold label is low contrast on the light World 1 walls; give it a badge.
   - Use the art in `art/ui/` and the style bible's UI section (docs/art); ask the art thread for a UI kit batch if pieces are missing.
1. Manager ability buttons (keys 1 to 4 and tap buttons), then the screenshot tour and the crispness test of docs/tech/08.
2. Phase 2 per ROADMAP once Lawson has played the slice.

## Known gaps

- Manager abilities have no buttons yet.
- Coins, Gems and Compost icons in `art/ui/` are drawn stand-ins until B12 is cleaned (`tools/art/draw_ui_icons.py`).
- Sound is procedural placeholder (`src/engine/audio.ts`) until Lawson's sound pack.
- Tiers above Legendary use borrowed art with a colour band until Batch 4 and later art (`tiers.yaml` emblem, burst and chest set to null).
- The debug bridge is always on; docs/tech/02 wants it compiled out of release builds.
- Saves are the slice's simple envelope, not yet the SPROUTSAVE format with SHA-256, slices and migrations of docs/tech/06; no export or import yet. Lawson's playable link keeps a save on their phone, so from now on a change to the save's shape needs `SAVE_VERSION` raised and a migration. Every field added so far is optional, and a save from before PR #12 loads (checked 2026-11-28).
- The Windows builds are unsigned (docs/tech/08, "Code signing").

## Open questions

None blocking.
