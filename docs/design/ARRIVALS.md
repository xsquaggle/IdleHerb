# Sprout Tower: Arrivals

Design version 0.6, draft, 2026-11-29. This file is the game's onboarding design: how and when every feature is shown to the player. It answers Lawson's ask of 2026-11-29:

> Such as a "tutorial" with slow progression unlocks, so not everything is thrown at the player at once. Opening a boring small "Book" button that holds so many confusion options leaves you not knowing where to start - so maybe its worth having an agent look into working everything into a good balance of progression, minimizing complication and maximizing fun, creativity, animations, satisfying rewarding unlocks, etc.

> They do not need ot and should not all unlock after the tutorial - I just mean gradual unlocks,that are gradiently introducied via tutorial indicators and explanations.

Owner: Game Designer. Companion files: [GDD.md](GDD.md) (rules, version 0.4), [EXPANSION.md](EXPANSION.md) (the long game, 0.5), [ROADMAP.md](ROADMAP.md), [CHANGES.md](CHANGES.md) part D (what this version changed) and `docs/audit/SECOND_PASS_2026-11-29.md` (why, and the build's work list).

## 0. How to read this file

- **Two files own two different things.** GDD 16 and EXPANSION 13 own the condition under which a feature's rules switch on. This file owns the moment the player meets the feature, where it lives on screen, and how it is taught.
- **No number of version 0.4 changes.** Every unlock condition of GDD 16 is as it was, and the rules behind a feature run from the moment it is earned. What this file adds is presentation. Section 11 lists the few first-pass rows of design 0.5 that move, and the questions flagged for the simulator.
- **Constants** in this file are presentation values for the client. They have names (Appendix C) so a playtest can tune them. None of them is read by the economy.
- Pip's lines in Appendix D are a first pass for the Writer. They follow GDD 2.3.

## 1. The calls on one page

| # | Call | Why |
|---|---|---|
| 1 | **Every feature has two moments: earned and arrived.** It is earned when its GDD 16 condition is met, and its rules run from then. It arrives when the game introduces it. Its buttons and screens do not exist before it arrives | The economy stays exactly as the simulator measured it, and the player still meets one thing at a time |
| 2 | **One arrival at a time, with breathing room.** Arrivals wait in a queue. After one plays, the next waits until the player has had time to use it | The slice put five new things on screen inside ten seconds at 1:31. The design did that, not only the build: GDD 16 rows 5 and 6 fire together |
| 3 | **Every arrival has the same four beats: Herald, Sprout, One line, Try it.** A new button grows out of a seed that Pip tosses. There is a full form and a short form, as for reveals | One ritual the player learns once. It is on theme, cheap to animate, and it makes an unlock a reward |
| 4 | **Arrive with a gift.** A new screen arrives at the first moment it has something to collect or do, not at the moment its rule starts | A new screen with nothing in it teaches nothing. The Morning Basket used to "appear" empty, four hours before its first crate |
| 5 | **Five doors.** The bottom bar starts empty and never holds more than five tabs. A tab never holds more than four pages. Everything else lives on the thing it belongs to | Lawson's "Book": one small button with many options. Twenty-five screens are planned for launch, so the limit has to be a rule |
| 6 | **Every list has a "Start here".** One pick is marked, at most three things are bright on a first visit, and the rest sits under a fold | The same problem inside a screen: the Compost Shop opens with eight items, the Ribbon Shop with fourteen, the skill tree with thirty nodes |
| 7 | **One guide: the Goal card.** It names the next step, shows its reward and what it unlocks, and points at the place to tap | The player always knows where to start |
| 8 | **One teaser at a time: the Seedling.** The next tab to come sits on the bar as a seedling with a ring that fills | The player can see what is next and how close it is. Nothing else locked is shown |
| 9 | **Three planned screens are folded away:** the Codex, the Milestones panel and the Chests panel | Fewer places. Each one lives better on something the player already uses |
| 10 | **Arrivals are a foundation, built in Phase 1.** A system is not done until its arrival is done | ROADMAP had onboarding as a Phase 4 polish pass. Lawson's direction makes it the centre |
| 11 | **Nothing is earned without a home.** A feature whose screen is not built yet is fenced: it does not arrive, and what it would have given waits | The slice unlocked seven features that had no screen |
| 12 | **Each of the first three Replants brings exactly one new thing:** the Compost Shop, then Floor Improvements, then Heirlooms | The first Replant used to open three systems at once |

## 2. Words

| Word | Meaning |
|---|---|
| **Earned** | The feature's unlock condition is met (GDD 16, EXPANSION 13). Its rules run |
| **Arrival** | The introduction of a feature. It plays once per save |
| **Full arrival** | All four beats. For a new tab, a new page, a new place or a new system |
| **Short arrival** | One line and one pointer, with no dimming. For a new behaviour of something already on screen |
| **Chain** | One arrival with several steps, each a single action (open the chest, hire, level up) |
| **Home** | Where a feature lives on screen once it has arrived |
| **Goal card** | The one pinned guide under the top bar |
| **Seedling** | The placeholder for the next tab or page, with a ring that fills toward its condition |
| **Start-here pick** | The one marked item in a list |
| **Calm** | A moment with no reveal, ceremony, open panel, Growth Spurt or visitor on screen |
| **Fenced** | Earned in the rules but held back, because its home is not in this build |

## 3. Where everything lives

### 3.1 Screen zones

Nothing ever overlaps another zone. The tower camera keeps the newest open floor clear of the top bar and the goal lane.

| Zone | Phone, held upright | PC and landscape | Holds |
|---|---|---|---|
| Top bar | A solid strip across the top | The same | Level badge, Coins with its rate and the Boost badge, Gems, later currencies, the settings gear |
| Goal lane | Under the top bar, one card wide | The top of the left column | The Goal card. Toasts appear here too, one at a time |
| Tower | The middle | The middle, with about four floors showing at 1080p (see the PC view below) | Floors, their signs and buttons |
| Left edge | Above the bar, left | The left column | The chest pile, the Morning Basket, Pip and Pip's bubble |
| Right edge | Above the bar, right | The right column | The Growth Spurt ring, the ability strip |
| Bar | Across the bottom, in thumb reach | The foot of the right column, with the pages it opens docked above it. Under the tower where the column is too narrow | Up to five tabs and the buy dial |

- Pip's bubble opens on the side away from whatever the arrow is pointing at. It never covers the target.
- A toast for the same thing replaces the one before it. A button the player cannot afford shakes and makes a soft thud. It does not raise a toast.
- **Touch sizes.** On a touch screen no text that must be read is smaller than capital height 7 art pixels, and no target is smaller than 44 by 44 points. The bar is 48 tall. The style bible's button sizes (16 to 24 tall) are mouse sizes.
- **PC view.** The tech plan picks the largest whole-number scale at which a 640 by 360 view fits (docs/tech/03), so 1080p, 1440p and 4K all show the same view, 360 tall: two floors. From design 0.6 a screen that is `VIEW_TALL_FROM = 1080` device pixels tall or more aims for a taller view, at least `VIEW_TALL_HEIGHT = 540` art pixels. A smaller screen keeps the tech plan's rule, because no whole-number scale gives it more: 2× is 360 to 539 tall, and 1× would halve every sprite.

  ```
  base  = 540 when the screen is 1080 device pixels tall or more, else 360
  scale = max(1, floor(min(deviceWidth / 640, deviceHeight / base)))
  ```

  | Screen | Scale | View, art pixels | The bar | Floors of 120 showing |
  |---|---|---|---|---|
  | 1280×720, the smallest window | 2× | 640×360 | under the tower | about 2.6 |
  | 1366×768 | 2× | 683×384 | under the tower | about 2.8 |
  | 1600×900 | 2× | 800×450 | under the tower | about 3.3 |
  | 1920×1080 | 2× (was 3×) | 960×540 | right column | about 4.3 |
  | 2560×1440 | 2× (was 4×) | 1280×720 | right column | about 5.8 |
  | 3840×2160 | 4× (was 6×) | 960×540 | right column | about 4.3 |

  The floor counts assume a top bar 24 tall and, where the bar is under the tower, a mouse-size bar 28 tall. With bars as tall as the slice's are today (about 86 in all), a 540 view would show 3.8 floors and a 360 view 2.3. Docking the bar and a slimmer top bar are what make it four.
- **On PC and landscape the bar docks in the right column** when the view is `BAR_DOCK_FROM = 960` art pixels wide or more, and the pages it opens dock above it. Nothing then covers the tower, and the tower column runs from the top bar to the bottom edge. On a narrower view the bar sits under the tower as on a phone, at mouse size.
- **Small windows stay small.** Under 1080 the view shows two and a half to three and a half floors. That is accepted. A tap anywhere on the tower harvests the floor that has been ready longest (GDD 6.1), the camera follows the Goal card's target, and managers soon run the lower floors.
- The tech plan's UI scale setting stays: a player on a big screen can pick the larger scale and the old view.
- These numbers are held as data until the Art Director (style bible section 3) and the engine (docs/tech/03 and 08) settle them.

The touch sizes and the PC view change style bible sections 3 and 16, and the tech plan's pixel grid rule. The Art Director owns the bible and the engine thread owns the tech plan. Both are asked to update them (section 12).

### 3.2 The bar: five tabs

A tab appears by an arrival and never before. Its pages appear the same way.

| Slot | Tab | Arrives (active player) | Pages, in the order they arrive |
|---|---|---|---|
| 1 | **Cards** | about 1:50, after the first hire | Managers (1:50), Plants (about 3:00), Heirlooms (third Replant), Style (the first cosmetic) |
| 2 | **Goals** | 5:00 to 7:00 | Today (story, daily goals, later the Baron's Challenges), Trophies (14:00), Week (Loomington), Calendar (day 2: the Garden Diary, later the Season Almanac and the weekend calendar) |
| 3 | **Learn** | about 16:00, player level 6 | Skills, Research (when the first project can be afforded) |
| 4 | **Replant**, renamed **Seasons** when the Harvest Festival arrives | a Seedling at 20:00, the tab at about 40:00 | Replant with the Compost Shop, Festival with the Ribbon Shop, later Generation with the Laurel Shop and Bloom with the Constellation map |
| 5 | **Map** | player level 14, about two hours of play | Places: the worlds, the field spots, the Workbench shed, the Museum, and the fairground at weekends |

### 3.3 Things on the edges

| Widget | Home | Arrives | What it does |
|---|---|---|---|
| **Chest pile** | left edge | 2:14, with the first Hiring Crate | Every chest lands here with a thud. A tap opens the top chest on the chest stage (section 9.2). There is no Chests panel |
| **Morning Basket** | beside the pile | with the first full basket | Shows a ring that fills over four hours. A tap empties it onto the pile |
| **Combo meter** | under the Coins chip | about 2:00 | Ten segments (GDD 6.3) |
| **Boost badge** | under the Coins chip | with the first timed boost | "Boost ×5" with the shortest timer. A tap lists every boost that is running (GDD 13.5 rule 7) |
| **Growth Spurt ring** | right edge | 11:00 | Fills with taps. Becomes the button when full, and a draining timer while a Spurt runs |
| **Ability strip** | right edge, and a button on the manager's own floor | about 9:00 | One chip per ability, with its cooldown. At most five chips show. More fold into a "+N" chip that opens a tray |
| **Buy dial** | right end of the bar | when a second floor has reached level 25 | ×1, ×10, Next, Max. It is a dial, not a tab. Holding the level button repeats from the start |

### 3.4 Every number is a door

A tap on a chip in the top bar opens the place where that currency is earned and spent. This is a shortcut. The bar is always the main way in.

| Chip | Opens |
|---|---|
| Coins | An income sheet: what each floor earns, and every multiplier with its source |
| Gems | The Gem Shop: chests with their odds and pity counters, Time Warp, later the Boutique |
| Level badge | Learn, on the Skills page |
| Compost, Ribbons | Replant or Seasons, on the matching page |
| Insight | Learn, on the Research page |
| Pollen | Cards, on the Plants page, at the Bench |

A chip appears the first time the player earns that currency in play, and flies in with it. The income rate on the Coins chip appears with the first hire and shows what the managed floors earn. Before that it is hidden, because nothing is earned without a tap.

### 3.5 Things on the tower

| Tap | Opens |
|---|---|
| A floor's hanging sign | The **floor sheet**: the next milestones as a ladder with their ×2 marks, the manager, the planters, later the Improvements and the Auto-Gardener switch. This is where milestones live. There is no Milestones panel |
| An empty planter | A small picker with the player's plants. Plants that are at home on this floor show a house mark |
| A manager | That manager's card |
| The veiled next floor | Its price plate, as now |
| The ticket plate | The Map |

### 3.6 The rules of the five doors

1. The bar holds at most `BAR_TABS_MAX = 5` tabs. A tab holds at most `TAB_PAGES_MAX = 4` pages. No screen is more than two taps away. A third level is always a sheet over the page (a card, an item), never another menu.
2. A tab opens on the page that has something to do, and that page puts the thing to do at the top.
3. A new system never gets a new tab once five exist. It becomes a page, a place on the Map, or a button on the thing it acts on. Tier Up is a button on the card. Restoring is a button on the heirloom. Full Bloom is a button on the plant.
4. Only one locked thing is shown per tab: the next page to come, as a Seedling page-tab with one line of hint. The bar shows one Seedling for the next tab.
5. Settings is a gear in the top bar. It holds settings only. Debug tools, the reveal theatre included, live behind the debug bridge.
6. A page holds at most `PAGE_SECTIONS_MAX = 3` systems. Each is a section with its own header. When the page opens, the section with something to do is open at the top, and the others are folded to one line each with their badge. So the cap counts what a page holds, not only how many pages there are. By week one the fullest pages are at the cap: Today (the story, daily goals, the Baron's Challenges), Calendar (the Garden Diary, the Season Almanac, the weekend calendar) and Plants (the plants, the Pollination Bench, Mutation). A fourth system on a page means a new page or a place on the Map.

### 3.7 What is no longer a screen

| Planned screen | Now |
|---|---|
| **Codex** (GDD 11.5) | The Cards pages show every card, with the ones not yet met as silhouettes with one line of hint. That is the Codex. A header on the Cards tab reads "Collection 14 of 132: +3.5% profit". Floors, worlds and visitors are logged on the Map (a stamp on each place). Entries, Gems and the +0.25% each are unchanged |
| **Milestones panel** (GDD 16 row 3) | The ring on each floor's level badge, and the ladder on the floor sheet |
| **Chests panel** | The chest pile and the chest stage. Odds and pity counters are on the stage and in the Gem Shop |
| **Quests panel** (GDD 16 row 7) | The Goal card and the Goals tab |
| **Events screen** | The fairground on the Map and the Calendar page |

## 4. How a feature arrives

### 4.1 The four beats of a full arrival

| Beat | Length | What happens |
|---|---|---|
| 1. **Herald** | 0.6 s | The tower dims by a third. Pip pops up, surprised. A ribbon opens across the goal lane with "New" and the feature's name. A rising chime |
| 2. **Sprout** | 1.0 s | Pip tosses a seed. It arcs from the place that earned it (the floor that opened, the level badge, the chest) to the feature's home. It lands, a shoot comes up, and it opens into the new button with a burst of leaves in the feature's colour |
| 3. **One line** | reading time | Pip says what it is for and the one thing to do. Two short sentences, 90 characters at most |
| 4. **Try it** | the player's own pace | A spotlight ring and the sprout arrow sit on the one thing to tap. Everything stays playable. The arrival is over when the player has done the action once. The action's own result is the reward, with a "First time!" stamp on the Goal card when a story step pays for it |

- Big systems (a tab, Replant, a world, a field activity) show a **feature card** in beat 1: the feature's icon in a card frame, its name, and one line. It is the reveal player's card with no rarity climb.
- After `ARRIVAL_NUDGE = 20 s` without the action, the dimming lifts and the arrow stays. After 60 s the arrival closes by itself. A small "?" dot stays on the feature's home until its first use.
- A tap skips to beat 4 after `ARRIVAL_SKIP_AFTER = 1 s`.

### 4.2 The short arrival

No dimming and no feature card. The new thing sprouts in place, Pip says one line, and the arrow points once. A short arrival tied to an event (the first Bumper tap, the first Golden Sprout, the first customer) plays on that event. If the queue is not free, the event plays with its normal effects, and the line waits for the next time it happens.

### 4.3 What an arrival never does

1. It never takes control away. Taps on the tower still harvest during every beat.
2. It never plays over a reveal, a ceremony, an open panel or a Growth Spurt, and never while a visitor is on screen.
3. It never opens a panel by itself. The player taps the new button.
4. It never shows more than one arrow.
5. It never repeats. Arrivals are stored in the save, so a reset layer, a reload or an import never replays one, and a new save plays them all again.
6. It never costs the Combo. An arrival pauses the Combo grace timer, as a reveal does (GDD 6.3).

### 4.4 Help that stays

- Every panel header has a small "?" that replays that page's line and picture. There is no help book.
- **Reduce motion:** the seed does not fly. The button fades in with a steady glow, the line shows, and the arrow does not bob.
- **Keys on PC:** when a thing with a hotkey arrives, its key cap is drawn on the button until it has been used three times (Space on the first tap hint, F on the Spurt, 1 to 4 on abilities).

### 4.5 The six indicators

These are all the tutorial signs in the game. Nothing else may mean "look here".

| Indicator | Means |
|---|---|
| **Sprout arrow** (the two-leaf mark, bobbing) | Tap this now. Only one at a time |
| **Spotlight ring** | The same, during a full arrival |
| **"New" ribbon** on a tab, page, card or row | You have not opened this yet. It leaves on the first open |
| **Green dot** | Something here is ready to collect, free |
| **Gold number** | This many things here can be bought or levelled up right now |
| **Seedling** with a ring | The next thing, and how close it is |

A badge is never shown for something the player cannot act on now. Colour is never the only signal: the dot and the number have different shapes.

### 4.6 Arrivals are moments

Arrivals use the `moment(tier, place, form)` call of EXPANSION 4.2. New rows for the moment table:

| Moment | Tier | Form |
|---|---|---|
| Short arrival | Uncommon | short |
| A new page or widget | Rare | full |
| A new tab | Epic | full |
| Replant arrives, a field activity arrives | Legendary | full |
| The Harvest Festival arrives | Mythic | full |

## 5. The queue

1. **One at a time.** An arrival is open from its Herald until its action is done or it closes by itself.
2. **Calm.** An arrival starts only in a calm moment (section 2) that has lasted `ARRIVAL_CALM = 2 s`.
3. **The gap.** After a full arrival closes, the next full arrival waits for this much play time: `ARRIVAL_GAP_EARLY = 20 s` in the first five minutes, `ARRIVAL_GAP_FIRST_RUN = 45 s` until the first Replant, and `ARRIVAL_GAP = 15 min` after it. A short arrival waits 20 s after any arrival, and 60 s after the first Replant.
4. **Chains have no gap, and never block.** The steps of one chain follow each other at once, because each step is one action. If the player does not take a step, it closes like any arrival (section 4.1), and whatever the step was holding back appears anyway.
5. **Nothing waits long.** Once earned, a feature waits for the gap for at most `ARRIVAL_MAX_WAIT_FIRST_RUN = 90 s` before the first Replant and `ARRIVAL_MAX_WAIT = 30 min` of play after it. Past that, only rules 1 and 2 hold it.
6. **Order.** When several wait, the lowest row number of GDD 16 and EXPANSION 13 goes first.
7. **A return opens gently.** The Welcome Back card comes first. Then at most one full arrival plays in the first 60 s of a session.
8. **The player can pull.** While something waits, Pip peeks out holding a seed packet. A tap on Pip plays the next arrival at the next calm moment and skips the gap.
9. **What runs while a feature waits.** Everything passive: the tap bonus, Bumper chance, XP, timers, Insight, goal progress, a Mastery star's profit. Only its buttons and screens wait.
10. **Rewards wait to be collected.** Daily goals, weekly goals and trophies keep their rewards until the player collects them with a tap. A trophy's profit bonus starts with the tap as well. Nothing expires, and a page with three or more rewards waiting has a "Collect all" button. A story step pays at once, on the Goal card. The simulator collects at once, so its runs do not move.
11. **Fenced features do not join the queue** (section 10).
12. **Home first.** A feature never arrives before its home. If its home is a tab, a page or a place that has not arrived yet, the feature waits for it, and the home goes first in the queue once both are earned. Its rules run in the meantime, and what it earns waits to be collected (rules 9 and 10). Where a feature has two homes, the first one to exist is enough.

## 6. Guidance

### 6.1 The Goal card

It replaces the one-line quest pin. It arrives at 0:15, after the first level is bought.

- It shows the active story step in plain words, a progress bar with numbers, the reward as an icon, and what the step unlocks as a silhouette ("New: ?").
- A tap on it moves the camera to the place the step needs and shows the sprout arrow there.
- When a step is done, the card flips to "Done", the reward flies from the card to its chip or the chest pile, and the next step slides in. The words "Quest done!" never appear alone.
- A step that needs skill (fill the Combo meter, land five Bumper taps) shows a live count. If it is still open after 90 s, Pip gives one coaching line.
- When the story is waiting on a timer or a long climb, the card shows the nearest other goal that can be collected, with a small tag that says which it is. It never sits still for an hour.
- Pip's lines are tied to the state they describe. A line that is no longer true goes away at once.

### 6.2 Start here

Every list of things to buy or pick follows one pattern.

1. The best next thing carries a "Pip's pick" ribbon. The rule for the pick is data, per list.
2. On the first visit at most three items are bright. The rest sit under a fold that says how many there are ("5 more upgrades"). One tap opens it, and it stays open.
3. Every item says what it does in a few plain words and shows the number before and after.
4. An item the player cannot afford yet shows how close they are as a thin bar.
5. Nothing is hidden or locked by this pattern. Everything the rules allow can be bought from the first visit.

| List | First visit | Pip's pick |
|---|---|---|
| Compost Shop | Rich Soil, Head Start and Loyal Staff are bright. Five more sit under the fold | Rich Soil, until it is at level 4 |
| Skills | Three big doors: "I like tapping", "I like collecting", "I like automating". The chosen branch opens with its first node glowing. Later tiers are silhouettes. The choice binds nothing | The cheapest open node in the branch with the most points |
| Research | One project per lane shows, and the next one in each lane is a silhouette | Sturdy Baskets, then the suggested first day of CONTENT 6 |
| Ribbon Shop | Two bundles side by side: "Faster now" (Golden Hour and the Auto-Gardener) and "A new world" (the deed to Mount Mitten). The rest under the fold | Faster now |
| Cards | Cards with a level-up ready come first, with the button glowing. "Level up all" appears after ten level-ups | The first ready card |
| Chest stage, after ten chests | "Open all" when five or more wait | |

### 6.3 The Seedling

- The bar shows the next tab to come as a Seedling: a seed in soil with a ring around it. The ring fills toward the tab's condition. A tap shows one line: what it is, and what is needed ("Reach level 6").
- A tab shows its next page the same way, as a Seedling page-tab.
- The Replant Seedling is a compost heap that piles up in five stages as pending Compost climbs to 440. Its sheet says what a Replant will give: "+N Compost: every floor earns X% more".
- There is one Seedling on the bar and at most one per tab. Other locked things are not shown.

### 6.4 The idle hint

In the first ten minutes, after `ARRIVAL_HINT_IDLE = 8 s` with no input, the sprout arrow shows the best thing to do: the Goal card's target if it can be done, else the cheapest thing the player can afford. After ten minutes only the Goal card pulses.

## 7. The first session, beat by beat

Times are targets for a new player. "Earned" names the GDD 16 row, whose condition is unchanged.

| # | Time | Earned | What arrives | Form | Home | Try it | The gift |
|---|---|---|---|---|---|---|---|
| 1 | 0:00 | row 1 | The planter and Pip. The screen holds nothing else but the settings gear | short | tower | Tap the planter | The first Coin. The Coins chip flies in with it |
| 2 | 0:10 | row 2 | The level button on floor 1, with the milestone ring on the level badge | short | floor 1 | Buy a level | The planter pays 2 |
| 3 | 0:15 | | The Goal card: "Grow the Windowsill to level 10" | short | goal lane | | |
| 4 | 0:35 | row 3 | The first milestone: the ring bursts and stamps "×2 speed" on the floor's sign | short | floor 1 | | Twice as fast |
| 5 | 0:40, 1:05 | row 4 | Floors 2 and 3, with the construction scene as it is. Pip's hemp line on floor 3 | | tower | | |
| 6 | 1:30 | row 5 | **The manager chain.** Step 1: the Welcome Chest lands in the middle of the screen | full, chain | chest stage | Tap the chest open | Nana Sprig, Basil Brumble and Rowan Rake, two copies each |
| 7 | 1:40 | row 5 | Step 2: the Hire button on floor 1 only | chain | floor 1 | Hire Nana Sprig | The windowsill harvests itself. The income rate appears on the Coins chip. 5 Gems, and the Gems chip flies in |
| 8 | 1:50 | row 5 | Step 3: the **Cards** tab, the first tab on the bar, with a gold "1" | chain | bar, slot 1 | Open Cards and level up Nana | Nana at level 2. The Hire buttons of floors 2 and 3 appear now, with no ceremony. They also appear if this step closes without the level-up, so hiring never waits on it |
| 9 | 2:00 | row 6 | The Combo meter. The tap bonus has been paid since the hire | short | under Coins | Tap five times | The first Combo step |
| 10 | 2:15 | row 5 | The **chest pile**: the first Hiring Crate lands on it | short | left edge | Tap the pile | Posy Seedwell and two more cards |
| 11 | 3:00 | row 8 | **Plants.** The seed packet lands on the pile. After its reveal the Cards tab gains the Plants page and the windowsill's planter glows | full | Cards, and the planters | Plant Garden Mint on the windowsill | Mint is at home there. 10 Gems |
| 12 | 4:00 | row 9 | The first level-up, and the level badge | short | top bar | | A Copper Chest on the pile and 10 Gems |
| 13 | after 4:00 | row 9 | The first Bumper tap | short, on the event | the tap | | Ten times the Coins, with a hit-pause |
| 14 | about 5:00 | | The Gem Shop, the first time 40 Gems are in hand | short | the Gems chip | Tap Gems | A Copper Chest can be bought |
| 15 | 5:00 to 7:00 | row 7 | The **Goals** tab, on the Today page, with a finished daily goal waiting. It arrives at the first calm moment after `GOALS_ARRIVAL_MIN = 5 min` when a daily goal is done, and at `GOALS_ARRIVAL_LATEST = 7 min` at the latest | full | bar, slot 2 | Open Goals and collect | A Wooden Crate and 10 Gems |
| 16 | 6:30 to 8:00 | row 10 | The first Golden Sprout drifts in | short, on the event | tower | Catch it | "Windfall! +N Coins" in words. 10 Gems |
| 17 | 9:00 | row 11 | The ability strip, with Tea Break ready | short | right edge and the Tea House | Press Tea Break | A full Combo for 60 s |
| 18 | 11:00 | row 12 | The Growth Spurt ring, empty | short | right edge | | |
| 19 | 12:00 | row 12 | The ring is full: the first Growth Spurt | full | right edge | Press it | The tower at ×3 for 20 s (section 9.4). 15 Gems |
| 20 | 14:00 | row 14 | Goals gains the **Trophies** page, with the first trophies waiting. The collection header appears on the Cards tab | full | Goals | Collect them | About five trophies: Gems, XP, and +1% profit each |
| 21 | 16:00 | row 15 | The **Learn** tab, on the Skills page, with five points | full | bar, slot 3 | Pick a door and spend a point | The first skill rank |
| 22 | 20:00 | row 17 | The Replant Seedling: the compost heap starts to pile up on the bar | short | bar, slot 4 | Tap it to see what a Replant gives | |
| 23 | 40:00 | row 17 | **Replant** is ready: the Seedling opens into the tab | full, chain | bar, slot 4 | Open it and Replant | The Replant ceremony (section 9.3): +440 Compost, every floor earns ×9.8 |
| 24 | 40:00 | row 18 | The Compost Shop, as the second step of the chain | chain | the Replant tab | Buy Rich Soil | Profit ×1.25. 10 Gems |

Row 13 of GDD 16, the Morning Basket, is earned at 15:00 and arrives with its first full basket, four hours later (section 8).

**The stretch to watch.** Rows 6 to 10 are the densest part of the session: one chain of three single actions and two short arrivals in about 45 seconds, because GDD 16 rows 5 and 6 are earned together and the first Hiring Crate follows at floor 4. It is five new things, each taught by doing it once. The first playtest should watch this stretch before anything else. If it reads as too much, the Combo meter (row 9) is the one to hold back, until floor 4 is open and the chest pile has been used once (section 11.2, flag 7).

What the player sees per stretch: three new things in the first minute and a half (all of them the core loop), then one chain, then one arrival about every 60 to 90 seconds until minute 7, then one every two to four minutes, then twenty quiet minutes of pushing floors toward the first Replant with the heap piling up on the bar.

## 8. After the first Replant

"Was" marks a first-pass row of design 0.5 that this file re-times. Rows of design 0.4 keep their conditions.

| Feature | Earned | Arrives | Home | The gift |
|---|---|---|---|---|
| Welcome Back | row 16 | At that return, before anything else | The Welcome Back card (section 9.6) | The Coins that grew |
| Boost badge, Morning Dew | the first timed boost | With that boost, short | Under the Coins chip | The boost itself |
| Morning Basket | row 13 | With the first full basket, usually on the first return | Beside the chest pile | A Wooden Crate |
| **Floor Improvements** | the **second** Replant. Was: the first | When a floor first reaches level 25 in the run after it | A build plate on the floor, and the floor sheet | Improvement I: that floor ×2, with its new prop |
| **Research** | row 18. Insight grows from the first Replant | When Insight first covers the cheapest project, and it is calm. The Insight chip arrives with it | Learn, the Research page | Sturdy Baskets can be started. 10 Gems |
| **Heirlooms** | row 19, the third Replant | As a chain after that Replant's ceremony | Cards, the Heirlooms page | The Sprouting Trowel, to equip |
| **Fishing**, and the Map | EXPANSION row 35, player level 14 | From the queue | The **Map** tab, slot 5, with Thymeford and the Millpond | The Bamboo Rod and a first cast |
| Weekend events | row 22, player level 12 | In the first session of the first weekend after it, once the Map has arrived (level 14; section 5 rule 12). A weekend that falls between the two still counts: its track fills and its steps wait to be collected | The fairground on the Map. The Calendar page lists it too, once that page exists | Step 1 of the fair's track |
| **Loomington** | row 20, the ticket | The world's own ceremony. Only the world arrives | The Map | Eight new floors |
| Customers | row 20 | With the first customer in the queue, short, on the event | The door of the Loomington tower | A tip |
| World Mastery | row 20 | From the queue, 15 minutes or more after Loomington. Thymeford's first star is already earned and waiting | Stars on the Map and on the roof sign | The star, and 1,000 XP |
| Weekly goals | row 20 | When the first weekly goal is done, or the next Monday | Goals, the Week page | A Silver Chest |
| **Garden Diary** | the first session on a new day. Was: the first return after an hour away | At the start of that session, after Welcome Back | Goals, the Calendar page | Page 1 |
| Bees and Pollen | row 21 | With the first Busy Bee, short, on the event. The Pollen chip flies in | Tower | 5 Pollen |
| Digging | EXPANSION row 38 | From the queue | A place on the Map | A first dig |
| Pollination Bench | row 23 | When the first job can be afforded. Until then it is a Seedling page-tab with the recipe silhouettes | Cards, the Plants page | The first hybrid job |
| Workbench, Treats | EXPANSION row 39 | From the queue | A place on the Map | A first Treat |
| Explorer branch | EXPANSION row 40 | Short, the next time Learn is opened | Learn, the Skills page | |
| Papaya Cay | row 24 | The world's ceremony. Weather arrives with the first change of weather, short | The Map | |
| Wardrobe, Style | EXPANSION row 41, Diary page 3 | With that page | Cards, the Style page | Pip's hat |
| **Harvest Festival** | row 26 | A Seedling page-tab from the day Papaya Cay is reached, with a ring toward 8 Ribbons. The full arrival comes at 8, and the tab's name becomes Seasons | Seasons, the Festival page | The Festival: Ribbons, a Crystal Chest and the Heirloom Pick |
| Ribbon Shop | row 26 | The second step of the Festival's chain | Seasons, the Festival page | Two bundles to choose from (section 6.2) |
| Auto-Gardener | row 27 | When it is bought, short | A switch on each floor sheet | |
| **Baron's Challenges** | the day after the first Festival. Was: player level 26 | At the start of that day's first session | Goals, the Today page | A first Forfeit |
| **Boutique** | the **second** Festival. Was: the first | After that Festival's ceremony | The Gem Shop and the Style page | |
| **Season Almanac** | Diary page 7. Was: player level 16 | With that page, beside the Diary's Silver Chest | Goals, the Calendar page | Page 1 |
| Mount Mitten | row 28 | The world's ceremony. Hearth Heat arrives with the first tap there, short | The Map | |
| Mining | EXPANSION row 45 | From the queue | A place on the Map | A first rock |
| **Tier Up** | EXPANSION row 45, with the Mine | When the player first holds the ore and Pollen for one tier-up | A button on the card itself | The first tier-up, with its reveal |
| Mutation | row 25 | When the first job can be afforded | Cards, the Plants page | |
| Head copies | row 29 | With the fifth star | The star's own moment | The copy |
| Skill tiers 4 and 5 | EXPANSION row 46 | Short, the next time Learn is opened | Learn | |
| New Generation, Big Bloom | EXPANSION rows 47 and 51 | Each as a Seedling page-tab in Seasons from the day its world is reached, and a full arrival when it can be held | Seasons | The ceremony |

New heirloom sets and deeper ores need no arrival. Their first drop is a reveal, and that is enough.

**How day 1 reads for an active player** (about three hours of play): the first hour as section 7, then Welcome Back and the basket on the first return, Floor Improvements at the second Replant, Research when the Insight is there, Heirlooms at the third Replant, Fishing and the Map at level 14, and Loomington late in the day. That is six full arrivals in about two hours of play, one about every twenty minutes, and never two together. Day 2 opens with the Garden Diary.

Why the three daily-rhythm systems move: design 0.5 put the Diary, the Almanac and the Challenges on a first return and on player levels 16 and 26, which an active player passes on days 1 to 3, beside Research, Heirlooms, Fishing, Loomington, Digging, Bees, the Bench and the Workbench. Counted against the calendar they spread out, and they arrive on the same day for every play style: the Diary on day 2, the Baron the day after he loses his first Festival (day 5 to 6), and the Almanac on the seventh day played.

## 9. Big moments

These are new ideas and fixes for the moments the game audit found flat. Each one uses art that exists unless section 12 lists it.

### 9.1 Buying

Lawson, 2026-11-28: "The UI needs to be highly decorated and feel more rewarding and more useful when you're spending money and buying upgrades."

- **The button.** A wood and brass plate. First line: "Level up ×10". Second line: what it adds ("+1.2K a second", or "+120 a harvest" before a manager). Then the price with a Coin. When it can be afforded the face is leaf green and a shine sweeps across it every four seconds. When it cannot, the face is wood and a thin bar shows how close the player is, so the button is never dead.
- **Each buy.** Coins fly from the Coins chip into the floor, so spending looks like planting. The floor breathes (2 pixels, 120 ms). The level badge ticks up. The milestone ring gains a notch. The rate on the floor's sign pops with the gain in green. A note plays, and each buy inside half a second steps one note up an eight-note scale, so holding the button plays a rising run.
- **A milestone.** The ring closes and bursts, "×2 speed" stamps onto the sign for a second and a half, the worker cheers, and the cycle bar visibly doubles its pace.
- **A hire.** The manager walks in from the entrance, waves, and their portrait drops onto the floor's sign as a nameplate. The first time ever, they say their one line. The floor's progress bar turns gold while it is managed.
- **A shop level.** The item's level pips fill one more, the before and after numbers count over, and a gold ripple runs up the tower.

### 9.2 The chest pile and the chest stage

- **Landing.** A chest drops onto the pile with a thud and a bounce. The pile shows the top chest and a count. Chests open lowest tier first, so the best is last.
- **The stage.** A tap on the pile closes any open panel and pushes the whole screen in to 2× on the chest, over a full stage backdrop with a spotlight. The HUD is hidden and no toast plays. The chest sprite is not scaled on its own: the whole view zooms by a whole number, so every pixel stays the same size (style bible section 3).
- **Odds first.** A small tag on the stage opens the chest's odds with the player's luck applied, and the three pity counters (GDD 8.3 rules 5, 7 and 8). The same sheet is in the Gem Shop.
- **Tap it open.** Each tap opens the lid a little more with a wobble and a brighter seam. A Wooden Crate takes one tap, and each chest tier takes one more, up to five. Holding taps for the player. These taps are not counted taps.
- **The reveal** follows the ladder of style bible section 19. The view pulls back to 1× for the Show, so the card is held up at full size.
- **The end screen.** Every card from the chest in a fan, each with what changed: a "New" ribbon, the copies gained with a bar toward the next level, or a glowing "Level up" that can be pressed right there.
- **Speed.** A tap skips to the Show after the first second. "Next chest" opens the next one without leaving the stage. The rules of EXPANSION 4.1 (the first of each tier in full, Quick reveals) apply.

### 9.3 The Replant ceremony: the season turns

The first Replant is the finale of the first session. It plays for about eight seconds the first time and about three after that, and can be skipped after one second from the second time on.

1. **Dusk.** The sky turns to dusk. From the top floor down, each floor's plants sweep away as a stream of leaves that runs down the tower to the compost heap at its foot. The workers wave.
2. **Night.** One quiet second. Fireflies gather over the heap, it glows gold, and the Compost counts up.
3. **Dawn.** The sun comes up, a gold ripple climbs the tower, and a title card reads "Season 2" with the gain in one line: "+440 Compost. Every floor earns ×9.8".
4. **The summary.** One card with three short lists: what you keep (cards, plants, card levels, Gems), what starts fresh (floor levels, hires), and what is new (the Compost Shop). One button: "Start Season 2".
5. **The first harvests** of the new season pop in gold with the multiplier beside them, so the player sees the soil is richer.

- The roof sign shows "Season N" for the world from then on. A reset reads as a step forward.
- Levels gained from the Replant's XP are one banner ("Level 4 to 7!") and their chests land on the pile one after another.
- **The Replant page** always says what a Replant gives: "Replant now: +N Compost. Every floor earns X% more", with the income before and after. Before 440 it shows the ring. The button glows by the rule of GDD 12.1.
- A new Compost record plays the Legendary form (EXPANSION 4.2).

The Harvest Festival, New Generation and Big Bloom each get a scene on the same pattern when they are built. Mayor Thyme's Festival and crowning poses are already drawn.

### 9.4 The Growth Spurt

When it starts, the sky jumps to bright noon and speed lines run up both sides of the tower. Workers move at three times their pace with small puffs at their feet. Coins from harvests have a gold rim. The Spurt ring becomes a timer that drains over the 20 seconds, and the Coins rate shows "×3". At the end the sky settles back and the ring is empty again, ready to fill.

### 9.5 Catches and boosts say what they gave

A caught Golden Sprout shows its name and its gift in words: "Windfall! +1.2M Coins", "Sunbeam! Boost ×5 for 30 s", "Tap Storm! Taps ×10 for 15 s". Every timed boost shows in the Boost badge with its time left.

### 9.6 Welcome Back

One card with a harvest basket. Lines appear one at a time and count up: the Coins the managers earned and for how long, the Morning Basket, research that finished, bench jobs that finished. One "Collect" button sends everything to its chip or the pile with a burst. If the time away was longer than the tower could store, the card says so in one line, and names the research that stores more once Research has arrived.

### 9.7 The entrance fills up

Each door has a small prop at the tower's entrance that appears when the door arrives: a parcel shelf (the chest pile), a noticeboard (Goals), a seed cabinet (Cards), a trophy shelf, a study lamp in the attic window (Learn), the compost heap beside the tower in five stages (Replant), and a signpost (the Map). A tap on a prop opens its door. The props are an echo, never the only way in. The ground floor ends up telling the story of what the player has unlocked. This layer needs new art and can ship after the rest.

### 9.8 Small touches

- **A buzz on phones** for a Bumper tap, a milestone and a chest opening, where the device allows it, with a setting to turn it off.
- **A first cast that always bites,** so the first fishing lesson cannot be missed (flagged in section 11).
- **The slice's last card.** After the first Replant and the first buy in the Compost Shop, the preview build shows one friendly card: this is the end of the preview, the tower keeps growing, and more arrives in the next build.

## 10. The fence

A feature is fenced when its home is not built in the running client. Each arrival row carries the build it ships in.

1. A fenced feature does not arrive and shows no button. If it is the next tab, its Seedling shows with the line "Coming in a later build".
2. What it would have given waits and is never lost: Skill Points bank, Insight starts from the day Research is built, a fenced chest stays on the pile.
3. A story step whose goal needs a fenced feature is skipped in that build.
4. A test fails if a feature can be earned in a build where it is neither given a home nor fenced.

**The Phase 1 slice** builds rows 1 to 20 and 22 to 24 of section 7, and the first three rows of section 8 (Welcome Back, the Boost badge and the Morning Basket), whose rules the slice already runs. Row 21 (Learn and the skill tree) and the rest of section 8 are fenced. The slice ends with the first Replant and the Compost Shop, as ROADMAP's Phase 1 scope says.

## 11. What this changes, and what is flagged

### 11.1 Changes that take effect in the design now

| Where | Was | Now |
|---|---|---|
| GDD 16, the last paragraph | "Nothing that is locked shows more than a silhouette and a one-line hint" | One Seedling on the bar and one per tab (section 6.3) |
| GDD 16 row 3, GDD 5.6 | "Milestones panel and buy modes" at the first milestone | The milestone ring and the floor sheet at the first milestone. The buy dial arrives when a second floor reaches level 25 |
| GDD 16 row 5, CONTENT 2.3 | Hire buttons appear on floors 1 to 3 when the Welcome Chest is opened | Floor 1's appears first. The others appear after the first card level-up |
| GDD 8.3, CONTENT 2.3 | The Welcome Chest, Hiring Crates and the first seed packet open as they are given | The player taps each one open |
| GDD 11.1 | The story step is pinned as one line | The Goal card |
| GDD 11.5 | The Codex is a screen | It is the Cards pages and the Map (section 3.7) |
| EXPANSION 5 rule 6 | Floor Improvements unlock after the first Replant | After the second |
| EXPANSION 11.1 | The Diary unlocks at the first return after an hour away | The first session on a new day |
| EXPANSION 11.2 | The Almanac unlocks at player level 16 | At Diary page 7 |
| EXPANSION 11.3 | The Challenges unlock at player level 26 | The day after the first Harvest Festival |
| EXPANSION 10.4 | The Boutique opens at the first Festival | At the second |
| ROADMAP Phase 1 and Phase 4 | Onboarding is a Phase 4 pass | The arrivals framework is Phase 1. Phase 4 keeps a tuning pass |

The five EXPANSION rows are first-pass numbers that the simulator has not fitted yet, so nothing measured moves.

### 11.2 Flagged, not changed

These would touch version 0.4's frozen run or need a measurement. They wait for the simulator or the playtest.

1. **Story step 24 parks the Goal card.** "Start a research project" follows the first Replant, and the cheapest project costs 50 Insight, which by the formula of GDD 10 takes an hour or more to grow. Steps 25 and 26 wait behind it. Proposed order: 25, 26, then 24. The Sprouting Trowel would then arrive a little sooner in real time, so the simulator should run it first. Section 6.1 covers the wait until then.
2. **The first Golden Sprout could come within ten seconds of floor 6 opening,** so the lesson is at the unlock. That is one extra visitor in the first ten minutes.
3. **Floor Improvements at the second Replant, and the three re-timed daily systems:** the simulator fits them with these conditions (EXPANSION 15.2, items 1 and 3).
4. **The first cast always bites:** one Common fish, once per save.
5. **Waiting in the queue** delays the use of a feature by 90 seconds at most before the first Replant and by 30 minutes of play at most after it. The simulator has no queue. This is far inside its error, and it is recorded here so nobody is surprised.
6. **Player level in a real first hour.** The game audit's player was level 2 at 9:36, where the design says level 3 at 7:00, and its own log shows the story parked on step 9 (fill the Combo meter) at 5:43. Without hold-to-tap that step is hard, and every story XP after it waits. Measure levels by time in a hand-played first hour once hold-to-tap works, before tuning any level-gated arrival.
7. **Rows 6 to 10 of section 7 are still five new things in 45 seconds.** Watch them in the first playtest. The fallback is to hold the Combo meter back until floor 4 is open.

## 12. For the other threads

### 12.1 Engine (the Phase 1 build thread)

The ordered work list is in `docs/audit/SECOND_PASS_2026-11-29.md`, section 5. In short:

1. An **arrivals table** in content (`tables/arrivals.yaml`): id, the unlock it follows, form, home, the extra "with a gift" condition, Pip's line, the try-it action, the moment tier, the order, and the build it ships in. The client reads it. No arrival is written in code.
2. An **arrival director** in the client: the queue of section 5, the four beats, the six indicators, Reduce motion, and saved state. Arrival state lives in the save, not in a separate browser key.
3. **Collecting:** the core holds the rewards of daily goals, weekly goals and trophies until a collect command. The simulator collects at once. The Welcome Chest, Hiring Crates and the seed packet become chests the player opens.
4. The bar, the Goal card, the chest pile and stage, the floor sheet and the Start-here pattern.
5. The fence, and its test.
6. The tech plan follows once the view is settled (section 3.1): docs/tech/03 (the pixel grid rule, its table of screens and the UI scale setting) and docs/tech/08 (the screens of the crispness test). docs/tech/08 also still says the phone preview asks for the phone to be turned sideways, which Lawson's "playable on phone and PC" and the upright layout here replace.

### 12.2 Balance simulator

Nothing to rerun now. The flags of section 11.2 are yours when their systems are built. Confirm that collecting at once and opening special chests at once leave the accepted run identical.

### 12.3 Art Director

- Update style bible section 3 (the PC view of section 3.1, with sprites at 2× on a 1080p screen, and the whole-screen push-in for staged scenes) and section 16 (touch sizes), or counter them.
- The arrivals kit, in the order the build needs it:
  1. **Tab and widget icons** at 24 and 32: the Map (a signpost), Learn (the sprout lightbulb exists), the chest pile, the Morning Basket empty and full, the buy dial, the Gem Shop.
  2. **The seed and the sprout:** a seed packet for Pip to hold (and Pip holding it, one pose), a seed, a shoot coming up in five frames at 32×32, and a leaf burst in four frames.
  3. **The compost heap** in five stages for the Replant Seedling and the ceremony, at icon size and at prop size, and fireflies.
  4. **The Replant ceremony:** a dusk and a dawn strip for the Thymeford backdrop if a palette shift does not read well, and the "Season" title ornament.
  5. **Feature card pictures** (108×100) for the big arrivals: Managers, Plants, Goals, Trophies, Skills, Replant, Research, Heirlooms, the Map. Until they exist, the feature's icon stands in.
  6. **The entrance props** of section 9.7: parcel shelf, noticeboard, seed cabinet, trophy shelf, attic lamp, signpost.
- The sprout arrow, the spotlight ring, the ribbons, the badges and the panels are drawn by hand on the grid, as the bible's UI kit says.

### 12.4 Writer

Pip's line for every arrival (Appendix D is the first pass), the "?" note for every page, each manager's one line on their first hire, the few plain words for every shop item, and the three lists on the Replant summary card.

### 12.5 Audio

For the sound plan: the Herald chime, the seed's toss and landing, the shoot and the leaf burst, the "First time!" stamp, the eight-note buying scale, the collect burst, the chest's thud on the pile and its taps on the stage, the Replant ceremony (dusk, the quiet night, dawn), and the Growth Spurt's drum layer.

### 12.6 QA

1. A scripted first session never has two arrivals open at once, and never two full arrivals inside the gap.
2. Every arrival shows its line and its arrow, and its try-it action works on a phone and on a PC.
3. The bar never holds more than five tabs, a tab never more than four pages, and a page never more than three sections.
4. Every feature that can be earned has a home or is fenced.
5. Arrivals survive a reload, an export and import, and a reset layer. A new save plays them all again.
6. A screenshot of every arrival, on a phone and on a PC, joins the screenshot tour.

## Appendix C. Presentation constants

| Constant | Value | Section |
|---|---|---|
| `BAR_TABS_MAX` | 5 | 3.6 |
| `TAB_PAGES_MAX` | 4 | 3.6 |
| `PAGE_SECTIONS_MAX` | 3 | 3.6 |
| `VIEW_TALL_FROM`, `VIEW_TALL_HEIGHT` | 1080 device pixels, 540 art pixels | 3.1 |
| `BAR_DOCK_FROM` | 960 art pixels wide | 3.1 |
| `ARRIVAL_CALM` | 2 s | 5 |
| `ARRIVAL_GAP_EARLY` | 20 s, in the first 5 minutes | 5 |
| `ARRIVAL_GAP_FIRST_RUN` | 45 s, until the first Replant | 5 |
| `ARRIVAL_GAP` | 15 min of play, after the first Replant | 5 |
| `ARRIVAL_GAP_SHORT` | 20 s, and 60 s after the first Replant | 5 |
| `ARRIVAL_MAX_WAIT_FIRST_RUN` | 90 s | 5 |
| `ARRIVAL_MAX_WAIT` | 30 min of play | 5 |
| `ARRIVAL_SESSION_OPENING` | one full arrival in the first 60 s of a session | 5 |
| `ARRIVAL_NUDGE` | 20 s | 4.1 |
| `ARRIVAL_SKIP_AFTER` | 1 s | 4.1 |
| `ARRIVAL_HINT_IDLE` | 8 s, in the first 10 minutes | 6.4 |
| `GOALS_ARRIVAL_MIN`, `GOALS_ARRIVAL_LATEST` | 5 min, 7 min | 7 |
| `CHEST_STAGE_TAPS` | 1 for a Wooden Crate, one more per chest tier, 5 at most | 9.2 |
| `BUY_SCALE_WINDOW`, `BUY_SCALE_NOTES` | 0.5 s, 8 | 9.1 |

## Appendix D. Pip's lines, first pass

| Arrival | Line |
|---|---|
| The planter | Hi! I'm Pip. Tap the planter! |
| The level button | Fresh mint! Spend Coins on the green button to grow more. |
| The first milestone | A milestone! This floor works twice as fast now. |
| Floor 2 | The Balcony Boxes pay more, but they take longer. |
| Floor 3 | Hemp! A tall farm crop for rope, canvas and paper. Our flagship. |
| The Welcome Chest | A Welcome Chest! Tap it to see who wants to work here. |
| Hire | Hire Nana Sprig, and the windowsill harvests itself! |
| The Cards tab | Two copies make a card stronger. Level up Nana! |
| Combo | Taps pay a bonus now. Keep tapping to build Combo! |
| The chest pile | New floors bring new managers. Chests wait here for you. |
| Plants | Plants help a floor. Mint feels at home on the windowsill! |
| The level badge | Level 2! Every level brings Gems and a chest. |
| A Bumper tap | A Bumper! Lucky taps pay ten times as much. |
| The Gem Shop | Gems buy chests. Tap your Gems to see. |
| The Goals tab | You finished a daily goal already! Collect it here. |
| A Golden Sprout | A Golden Sprout! Catch it before it drifts away. |
| Tea Break | Old Moss knows a trick. Press Tea Break to fill your Combo! |
| The Spurt ring | Every tap fills this ring. |
| The first Growth Spurt | It's full! Press it and tap like the wind! |
| Trophies | You've been winning trophies all along! Each adds 1% profit. |
| Learn | Five Skill Points! Pick how you like to play. |
| The Replant Seedling | The compost heap! When growth slows, it becomes richer soil. |
| Replant | The heap is ready! Replant, and everything grows back faster. |
| The Compost Shop | Spend Compost here. Rich Soil first! |
| Welcome Back | Welcome back! Your managers kept working. |
| The Morning Basket | This basket fills every four hours, even while you're away. |
| Floor Improvements | A floor at level 25 can be improved. Build it for double profit! |
| Research | You've learned a lot! Start your first project. |
| Heirlooms | An old trowel with a little magic. Put it on the shelf! |
| The Map | There's more to Thymeford than the tower. Let's go to the Millpond! |
