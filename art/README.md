# Sprout Tower game sprites

True-size sprites on the 640×360 art-pixel grid, in the 76-colour master palette. Rules are in [docs/art/STYLE_BIBLE.md](../docs/art/STYLE_BIBLE.md).

Everything here comes from Asset Batch 1 (17 of its 18 images; its manager image was replaced by Batch 2 round 8), Asset Batch 2 (prompts 1 to 23, plus the four manager sheets of round 8) Asset Batch 3 (Loomington, all 17 images) and Asset Batch 4 Part 1 (images 1 to 11 and 13: the Loomington workers and managers and Mayor Thyme's crowning; image 12, Baron Fauxliage, waits for a redo). All of it is at the **automatic pass** stage.

| Folder | Contents |
|---|---|
| `walls/` | All ten World 1 back walls and the eight Loomington (World 2) back walls, 336×104, in plain master colours. World 2 files start `w2_`. `walls/veiled/` holds each wall as the game shows it. `walls.json` lists world, floor, open-sky walls and the veil |
| `props/floor03_hemp_patch/` | Seven props for the Backyard Hemp Patch. `floor.json` gives each prop's place on the 360×120 floor (feet on y 112, inside x 20 to 340, like every floor file) |
| `props/floor08_ropewalk/` | Five props for the Ropewalk and Twine Shop, with `floor.json` |
| `props/floor09_soap_workshop/` | Five props for the Soap and Scent Workshop (kettle and stove, mould table, drying rack, lotion shelf, the manager's stool and side table), with `floor.json` |
| `props/w2_floor01_rooftop_garden/` to `props/w2_floor08_emporium/` | Loomington rooms (World 2 floors 1, 2, 3, 4, 6, 7 and 8; the bistro, floor 5, has its wall only): four props each, with `floor.json` giving every piece's place on the 360×120 floor (feet on y 112), the tap target and the manager's spot. The two worker parts of each room point at the idle frame of `actors/w2_floorNN_worker1/` and `worker2/` (80×80, feet on the floor line) and name their `frames.json` |
| `backgrounds/w2/` | Loomington background layers, one pixel per art pixel: the far skyline, the river with its stone bridge and the riverside street (360×90 each, repeating left to right), and the town in two pieces (116×90) that stand at the two screen edges beside the tower. `layers.json` gives depth, suggested scroll speed, outline and whether a layer repeats |
| `props/harvest/` | Tied sheaf, stook, drying rack and combed fibre |
| `plants/` | Fibre hemp in five growth stages (32×96), Seed Hemp, staked Longstalk Hemp, the Giant Show-Hemp cane in three stacking pieces, and basil, rosemary, lavender, thyme, sage and chamomile in five stages each (72×90), all in the one shared planter. `plants/herb_layers/` holds the planter and each foliage layer on its own. `plants.json` gives anchors, layer offsets and the cane stacking |
| `actors/w1_floor01_gardener/`, `…floor02…`, `…floor03…` | The lead workers of floors 1 to 3: nine 80×80 frames each (idle, blink, cheer, three walk frames, two work frames, carry). `layers/` holds the shared head, blink patch, body layers and props. `frames.json` gives the frame list, head offsets and the layer recipe |
| `actors/floor08_ropewalk/` | The two ropewalk workers, one standing pose each |
| `actors/w1_floor04_worker1/` to `…floor10_worker1/` | Batch 2 workers: two per floor for floors 4 to 9 and the HQ clerk of floor 10. Nine 80×80 frames each, in the same order as the gardeners. `frames.json` names the person, the source sheet and the feet line. The floor 4 potter was redrawn clean-shaven by hand (`docs/art/tools/edit_floor04_potter.py`, run after `clean_batch02.py`) |
| `actors/w1_floor01_worker2/`, `…floor02…`, `…floor03…` | The second worker of floors 1 to 3, same layout |
| `actors/w1_floor01_manager/` to `…floor10_manager/` | The ten fixed managers of World 1 (Nana Sprig, Basil Brumble, Rowan Rake, Posy Seedwell, Fern Petrie, Juniper Jones, Old Moss, Captain Kelp, Clementine Zest, Granny Evergreen): four 96×96 frames each (stand, work, cheer, big moment), feet on y 92. `frames.json` names the person, design id, rarity and floor. |
| `actors/w2_floor01_worker1/` to `…floor08_worker2/` | Batch 4 workers of Loomington: two per floor for all eight floors (the bistro's are new). Nine 80×80 frames each, feet on y 76, in the World 1 order (idle, blink, cheer, three walk frames, three work frames). `frames.json` names the person, world, floor, source sheet and feet line |
| `actors/w2_floor01_manager/` to `…floor08_manager/` | The eight fixed managers of Loomington (Bram Applewhite, Olive Ledger, Tansy Treadle, Kit Foldaway, Barley Biggs, Hazel Thimble, Bjorn Barrow, Madame Loom): four 96×96 frames each (stand, work, cheer, big moment), feet on y 92, laid out like World 1. `frames.json` adds each sheet pose. Olive's mint in her big moment was redrawn by hand (`docs/art/tools/edit_olive_mint.py`, run after `clean_batch04.py`); Bjorn lifts three blocks, not four, and Madame Loom's thread loop was drawn tighter, so both fit the frame |
| `visitors/` | The six visitors in two-frame loops, 32×32: Golden Sprout, Sunbeam Sprout, Tap Storm Sprout, Dewdrop, Mystery Crate, Busy Bee. `visitors.json` gives the frames and pivots |
| `story/pip/` | Pip, the sprout helper: nine 48×48 poses (smile, blink, talk, wave, jump, surprised, thinking, sad, peek). `layers/` and `pip.json` hold the parts |
| `story/mayor_thyme/` | Mayor Thyme, who hosts the Grand Harvest Festival: four poses (proud with the rosette, pinning it, cheering with his hat, cutting the ribbon) in 96×104 frames with the feet on y 100, a taller frame than a manager's for his top hat; and from Batch 4 four crowning poses (05 to 08: presenting the crown on its cushion, crowning a Head, raising the crown, clapping) in 96×128 frames with the feet on y 124. `mayor_thyme.json` lists the first four under `frames` and the crowning under `crowning` |
| `chests/` | All six chest tiers, 96×80. Wooden Crate (`common`) and Golden Chest (`legendary`) from Batch 1: one base, four lids and a crack shadow each. Copper, Silver, Crystal and Starlight from Batch 2: a base and a lid for each of the four steps. `chests.json` gives the draw order and maps the design ids (`chest.copper` and so on) to these names. `frames/` holds the four composed frames of each chest |
| `cards/frames/` | The six large card frames, 180×240, Common to Exotic. The picture window is transparent. `frames.json` gives each window, where the 108×100 card picture goes, the full eleven-rarity `ladder` and the five frames `to_come` with Asset Batch 4 (Mythic, Godly, Ungodly, Holy, Grailed) |
| `icons/rarity/` | The six rarity emblems, 48×48. `rarity.json` gives the order, the full eleven-rarity `ladder` and the five emblems `to_come` with Asset Batch 4 |
| `effects/reveal/` | One burst per rarity, four frames each (start, expand, peak, scatter), 48×48 with the origin at the centre. `bursts.json` lists them. Played at the Burst beat of the reveal ladder (style bible section 19) |
| `cards/plants/` | 26 card pictures, 108×100: the six hemp cards, 13 World 1 herbs, the four Loomington herbs (Rosemary Topiary, Royal Lavender, Silver Sage, Creeping Thyme) and the three hybrids (Honeymint, Pepperleaf Basil, Sunset Sage). `cards.json` gives each picture's plant id and rarity |
| `icons/seeds/` | Four hemp seed packets, two seed jars, scoop and sack, 48×48 |
| `icons/products/` | Twelve hemp product icons, 48×48 |
| `icons/currency/` | Six currency icons, 48×48: Insight, Pollen, Skill Points, Shells, Snowmarks, Fair Tickets. Coins, Notes, Gems, Compost and Ribbons come from B12 later |
| `icons/heirlooms/` | Seven heirloom icons, 48×48: Clover Locket, Moonstone Birdbath, Bramble Gloves, Whetstone of Plenty, Heirloom Spindle, Canvas Guild Banner, Golden Rope Coil. `heirlooms.json` gives each design id (`artifact.*`) and rarity. The other heirlooms still use their B11 pictures |
| `icons/ui/` | 24 menu and stat icons at 32 pixels. The 24 and 16 pixel files are stand-ins until those sizes are redrawn by hand |

**Automatic pass** means the sprite has the right size, only master palette colours, a colour count within budget, on-or-off transparency and an ink outline. It still needs the hand polish and the Gate B review from the style bible before it counts as final. It is good enough to build and test the game with.

## Three things the engine needs to know

- **The wall veil.** Back walls are drawn in plain master colours and shown a quarter of the way toward `stone-3` (`#6B5F87`). That is what keeps a wall quieter, darker and cooler than the props in front of it. Use the files in `walls/veiled/`, or apply the same blend to the plain files. The veil is the only place where a drawn pixel is not a master colour.
- **Open-sky walls.** The backyard and market walls are transparent above the hedge and the stone wall, and in Loomington the rooftop garden and the brickyard above their walls. The world's sky shows through.
- **Worker frames are flip-book frames and a rig at once.** The nine frames can be played as they are. The layers rebuild every frame from one shared head, a body per pose and a prop, by the recipe in `frames.json`.

## Where it came from

The raw sheets are in project files under `art/batch01/round1_raw/` to `round6_raw/` and `art/batch02/raw_prompts07_17/`, `art/batch02/raw_round8/` and `art/batch03/raw/`. The passes are `docs/art/tools/clean_batch01_round4.py` (round 4), `docs/art/tools/clean_batch01_parts.py` (all other Batch 1 rounds), `docs/art/tools/clean_batch02.py` and `docs/art/tools/clean_batch03.py`, and the before/after sheets are in `docs/art/cleanup/`.

Still to make by hand: one fixed head per character from the Face Kit, the 24 and 16 pixel icons, and the polish items listed in `docs/art/HANDOFF.md`.
