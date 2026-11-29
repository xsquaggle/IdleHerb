#!/usr/bin/env python3
"""Builds ASSET_BATCH_05.md: Floor Improvements for Thymeford, the four top Sprouts, and fishing at the Millpond.
The first batch of design 0.5's new art (EXPANSION section 15.3, ROADMAP section 3, Phase 2b steps 1 to 3). The style
suffix and hemp guards are read word for word from section 21 of the style bible; sizes and rules for the new families
are in sections 3 and 13 (bible v1.9).

Lessons from Batches 2 to 4 built in here: every image states its size in art pixels ("big square pixels"); a sheet
that holds pieces for a room attaches that room's picture; tier looks are named by colour and ornament, never by the
tier word alone; nothing religious, and wings only on the Exotic prism.

Usage: python3 build_asset_batch_05.py ../ASSET_BATCH_05.md
"""
import os
import re
import sys

OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- fixed blocks, from STYLE_BIBLE.md section 21
bible = open(os.path.join(HERE, '..', 'STYLE_BIBLE.md'), encoding='utf-8').read()
sec21 = bible.split('## 21. The fixed prompt suffix', 1)[1].split('### Prompt grammar', 1)[0]
blocks = re.findall(r'```text\n(.*?)\n```', sec21, re.S)
STYLE, BG_T, BG_P, HEMP, HEMP_P = blocks
assert STYLE.startswith('STYLE (Sprout Tower house style v1)') and HEMP.startswith('HEMP LOOK') and HEMP_P.startswith('HEMP PRODUCTS')

REF = ("Use the reference images attached in this chat for style only (pixel size, outline, shading, colours). "
       "Do not copy their content.")
CAST = "CAST: characters invented for this game, not based on any real person or any existing cartoon character."
GRID = "evenly spaced, each in its own cell, nothing touching or overlapping, nothing cut off by the edge"
NO_FX = ("No sparkles, glints, light rays, motion lines, music notes, stars or floating dots anywhere in the image. "
         "The game adds those.")
FILES = ("FILES: after the image, please also give me a zip file with (1) the sheet as exact pixel art, every art pixel "
         "the same whole number of image pixels, (2) each item, frame or layer as its own transparent PNG at true size, "
         "one image pixel per art pixel, and (3) a slices.json that names each item and gives its box on the sheet. "
         "If you cannot make the zip, the image alone is fine.")
FLAG = ("Names are first-pass names from design version 0.5 (EXPANSION.md); the Writer may rename them. Each look is "
        "described, not named, so a rename is fine.")
NO_SIGNS = "No wings, no halo above anything, no cross, star of any faith or other religious sign."
# The Exotic prism is the only thing in the game with wings (bible section 8)
NO_SIGNS_EXOTIC = ("No wings except the Exotic prism's tiny pair, no halo above anything, no cross, star of any "
                   "faith or other religious sign.")
NO_SIGNS_SPROUT = ("No feathered or insect wings (the two leaves do the flapping), no halo above anything, no "
                   "cross, star of any faith or other religious sign.")
LADDER = ("The game has eleven rarities, each clearly grander than the one before. The attached picture of eleven "
          "badges shows them in order, left to right: Common, Uncommon, Rare, Epic, Legendary, Mythic, Exotic, Godly, "
          "Ungodly, Holy, Grailed.")
# Each tier as colours and its second cue (style bible section 8), for things that come in eleven tiers
TIERS = [
    ("Common", "plain wood and dark iron with round rivets"),
    ("Uncommon", "fresh leaf green with a small pair of leaves"),
    ("Rare", "sapphire blue with silver trim and a diamond-shaped blue gem"),
    ("Epic", "amethyst purple with a tall violet crystal"),
    ("Legendary", "gold with a small sun-and-laurel medallion"),
    ("Mythic", "deep midnight blue with flowing green-teal and violet aurora bands and a small fully open teal and "
               "violet flower"),
    ("Exotic", "pearly prism colours (teal, rose and lavender) with a small faceted prism that has two tiny feathered "
               "wings"),
    ("Godly", "polished white gold with a tiny crown of sprout-leaf points and short gold sunburst spikes"),
    ("Ungodly", "plum-black with a thin ruby-red edge and a small eclipsed sun (a black disc with a ruby and gold "
                "corona)"),
    ("Holy", "pearl white and cream with pale sky-blue and rose sheen, a round pearl on a little cloud inside a thin "
             "silver ring"),
    ("Grailed", "liquid shining gold with thin stripes of wood brown, leaf green, sapphire blue, amethyst, gold, aurora "
                "teal, prism rose, white gold, ruby red and pearl white braided in, and a tiny golden watering can"),
]
TIER_LIST = "\n".join("%d. %s: %s." % (i + 1, n, d) for i, (n, d) in enumerate(TIERS))

P = []


def add(n, title, fname, shape, size, transparent, refset, purpose, breakdown, flag, body, hemp=False, bg=BG_T,
        cast=False, ref=REF, extra=None):
    assert n == len(P) + 1, 'prompts must be numbered in order'
    parts = [ref, body]
    if cast:
        parts.append(CAST)
    if hemp == 'plant':
        parts.append(HEMP)
    elif hemp == 'product':
        parts.append(HEMP_P)
    parts += [STYLE, bg, f"Image shape: {shape}.", FILES]
    text = "\n\n".join(parts)
    # the design word list (GDD 2.3): planter, never the three-letter word
    assert not re.search(r'\bpots?\b', text, re.I), f'prompt {n} says pot'
    # never in a sprite (Lawson, 2026-11-26; hemp art rules; EXPANSION section 14)
    assert not re.search(r'\bmortar|\bpipes?\b|\bcigar|\bsteam\b(?! )|mushroom|\bcrack|dynamite|explosive|\bhalo\b(?! above)',
                         body.replace('no steam', '').replace('No steam', ''), re.I), n
    P.append(dict(n=n, title=title, fname=fname, shape=shape, size=size, transparent=transparent, refset=refset,
                  purpose=purpose, breakdown=breakdown, flag=flag, extra=extra, prompt=text, bg=bg,
                  att=re.findall(r'`([^`]+\.png)`', extra or '')))


# ---------------------------------------------------------------- Round 1: Floor Improvements for Thymeford (Set A)
# EXPANSION section 5: three Improvements per floor, I a small tool or sign, II a second rack or a helper prop, III a
# showpiece. Sizes and rules: bible v1.9, sections 3 and 13. The examples of EXPANSION 5 rule 7 are used where they fit;
# the other names are the Art Director's first pass, for the Writer. Each sheet attaches its two rooms.
IMPROVE = ("Six new decorations for two rooms of a cozy pixel-art idle game about a herb-growing tower, laid out in two "
           "rows of three, " + GRID + ". Row 1 belongs to the first room named below and row 2 to the second; the "
           "pictures of both rooms are attached. A room gains these pieces as it grows, so each one is drawn in the "
           "same materials, colours and style as its room, looks as if it belongs there, and is not a copy of "
           "anything already in it. In each row, left to right: a small piece, a medium piece and a big showpiece. "
           "Each is seen from the front and a little above, like the room pictures, and stands on a flat floor unless "
           "its description says it hangs on a wall. SIZE: the sizes are in big square pixels; keep every piece at its "
           "size, so the showpiece is about twice as wide as the medium piece.")
NO_PEOPLE = "No people and no animals, and nothing written on any sign, label or plaque. "


def improve(n, title, fname, room_a, room_b, a, b, refs, hemp=False, note=None):
    names = [x[0] for x in a] + [x[0] for x in b]
    body = (IMPROVE + "\n\n"
            "Row 1, " + room_a + ":\n" + "\n".join("%d. %s" % (i + 1, x[1]) for i, x in enumerate(a)) + "\n\n"
            "Row 2, " + room_b + ":\n" + "\n".join("%d. %s" % (i + 4, x[1]) for i, x in enumerate(b)) + "\n\n"
            + NO_PEOPLE + NO_FX)
    add(n, title, fname, "landscape 3:2", "about 1536×1024", "Yes", "A",
        "Floor Improvements (design 0.5): every floor gains three props as it grows in a run, I, II and III, and loses "
        "them at a Replant. They show the room filling up again each run.",
        "6 props: I up to 24×24, II up to 40×48, III up to 64×64 art pixels, placed in the room by hand. First-pass "
        "names: " + ", ".join(names) + ".",
        FLAG, body, hemp=hemp,
        extra="With this prompt also attach " + refs + (" " + note if note else ""))


improve(1, "Floor Improvements: Windowsill Planter and Balcony Boxes", "b05_01_improve_floor01_floor02.png",
        "the Windowsill Planter (a sunny kitchen windowsill with terracotta planters)",
        "the Balcony Boxes (a little balcony with flower boxes and iron railings)",
        [("Self-Watering Saucer", "A glazed blue-green saucer under a small terracotta planter of basil, with a clear "
                                  "glass water bulb standing upside down in the soil, about 20 wide and 24 tall."),
         ("Sunny Spot", "A small three-step wooden plant stand holding three little terracotta planters of seedlings, "
                        "with a round brass reflector shaped like a sun on a stick behind them, about 32 wide and 40 "
                        "tall."),
         ("Bigger Planter", "A long, deep terracotta window-box planter on short wooden legs, overflowing with basil, "
                            "lavender and trailing thyme, with a painted green stripe along its front, about 64 wide "
                            "and 40 tall.")],
        [("Trellis", "A small wooden lattice panel with a climbing pea vine and two white flowers, standing in a "
                     "narrow wooden planter box, about 20 wide and 24 tall."),
         ("Herb Ladder", "A narrow wooden ladder shelf leaning back a little, with a small planter of herbs on each of "
                         "its three steps, about 32 wide and 48 tall."),
         ("Flower Box Garden", "A big painted green flower box on curly black iron legs, bursting with pink geraniums, "
                               "lavender and trailing ivy, with a little watering can hooked on its side, about 64 "
                               "wide and 44 tall.")],
        "`B4_floor01_windowsill_planter_v2.png` and `B4_floor02_balcony_pots_v2.png` from your expansion pack, the two "
        "rooms these pieces belong to.")

improve(2, "Floor Improvements: Backyard Hemp Patch and Garden Shed Nursery", "b05_02_improve_floor03_floor04.png",
        "the Backyard Hemp Patch (a sunny backyard where tall hemp is grown as a farm crop, with a fence and a "
        "wheelbarrow)",
        "the Garden Shed Nursery (a cosy potting shed full of seedlings, seed trays and garden tools)",
        [("Drip Hose", "A neat coil of green garden hose with a brass tap, hanging on a short wooden post, about 24 "
                       "wide and 20 tall."),
         ("Sturdy Stakes", "A wooden barrel holding a bundle of tall straight wooden garden stakes and a big ball of "
                           "cream twine, about 28 wide and 48 tall."),
         ("Bale Wagon", "A small wooden farm wagon with red-painted wheels, loaded with three neat bales of long, pale "
                        "golden stalks tied with cream rope, about 64 wide and 48 tall. No leaves on the bales.")],
        [("Seed Caddy", "A small wooden caddy of folded seed packets with plain coloured fronts and no writing, about "
                        "24 wide and 16 tall."),
         ("Seedling Rack", "A slatted wooden seedling rack with two shelves of seed trays full of tiny green herb "
                           "sprouts, about 40 wide and 48 tall."),
         ("Cold Frame", "A cold frame: a low wooden box with a glass lid propped open on a stick, packed with rows of "
                        "young herb seedlings, about 64 wide and 40 tall.")],
        "`B4_floor03_backyard_patch_v2.png` from your expansion pack and your Batch 1 picture "
        "`b01_04_floor03_hemp_patch_props.png`, for the first room.",
        note="The second room is the garden shed nursery in the Set A picture you attached at the start.",
        hemp='product')

improve(3, "Floor Improvements: Glass Greenhouse and Farmers' Market Stall", "b05_03_improve_floor05_floor06.png",
        "the Glass Greenhouse (a bright glasshouse with glass cases of herbs and green ironwork)",
        "the Farmers' Market Stall (a market stall with a striped awning, crates and baskets of herbs)",
        [("Garden Thermometer", "A brass garden thermometer with a round dial and no numbers, on a pointed wooden "
                                "stake, about 12 wide and 28 tall."),
         ("Plant Stand", "A tiered white wrought-iron plant stand with three shelves of small herbs in planters, about "
                         "40 wide and 48 tall."),
         ("Glass Terrarium", "A showpiece glass case on a carved wooden stand, shaped like a little greenhouse with a "
                             "peaked glass roof and a gold knob on top, full of lush herbs and soft green moss, about "
                             "56 wide and 60 tall.")],
        [("Chalkboard Easel", "A small blank chalkboard on a folding wooden easel, with a chalk doodle of a two-leaf "
                              "sprout and no writing, about 20 wide and 28 tall."),
         ("Crate Rack", "Two wooden crates stacked on their sides, full of herb bunches tied with string, about 40 "
                        "wide and 40 tall."),
         ("Market Barrow", "A wooden handcart with two big wheels and a red-and-cream striped canopy, piled with "
                           "baskets of herbs and jars of golden honey, about 64 wide and 60 tall.")],
        "`B4_floor05_greenhouse_v2.png` and `B4_floor06_farmers_market_v2.png` from your expansion pack, the two rooms "
        "these pieces belong to.")

improve(4, "Floor Improvements: Tea House and Ropewalk", "b05_04_improve_floor07_floor08.png",
        "the Tea House (a cosy tea room with a dresser of teapots, a low tea table and lace)",
        "the Ropewalk and Twine Shop (a long workshop where pale hemp fibre is twisted into rope and twine)",
        [("Copper Kettle", "A small round copper kettle on a little black iron trivet, with no steam, about 24 wide and "
                           "20 tall."),
         ("Window Seat", "A short wooden bench with a plum velvet cushion and two round lavender pillows, about 40 "
                         "wide and 28 tall."),
         ("Garden Terrace", "A little round white wrought-iron tea table with two curly chairs, a cream-and-plum "
                            "striped parasol over it and a tiered cake stand on the table, about 64 wide and 64 "
                            "tall.")],
        [("Rope Peg", "A wooden peg hanging on the wall with a neat coil of finished cream rope hanging from it, about "
                      "20 wide and 24 tall."),
         ("Spool Rack", "A wooden rack holding six big spools of twine in cream, gold and soft green, about 40 wide and "
                        "44 tall."),
         ("Rope Wheel", "A big hand-cranked rope-making wheel: a tall wooden frame painted red and gold with a large "
                        "spoked wheel and three hooks, and three strands of cream yarn twisting from the hooks into "
                        "one rope, about 60 wide and 64 tall.")],
        "`B4_floor07_tea_house_v2.png` from your expansion pack and your Batch 1 picture "
        "`b01_15_floor08_ropewalk_twine_shop.png`, the two rooms these pieces belong to.",
        hemp='product')

improve(5, "Floor Improvements: Soap and Scent Workshop and Sprout Tower HQ", "b05_05_improve_floor09_floor10.png",
        "the Soap and Scent Workshop (a warm workshop where soap is made, with a soap kettle, moulds and drying racks)",
        "Sprout Tower HQ (the grand head office at the top of the tower, with a big desk, a trophy cabinet and green "
        "leather)",
        [("Soap Stack", "A stack of four soap bars wrapped in pastel paper, tied with twine and a sprig of lavender, "
                        "about 20 wide and 16 tall."),
         ("Drying Rack", "A wooden rack with three shelves of pastel soap slabs drying, about 40 wide and 48 tall."),
         ("Soap Cabinet", "A glass display cabinet on curved wooden legs, full of pastel soaps, round bath fizzers and "
                          "gift boxes tied with ribbon, with a small gold crown ornament on top, about 56 wide and 64 "
                          "tall.")],
        [("First Planter Picture", "A small picture in a gold frame, hanging on the wall, of a little windowsill "
                                   "planter with a sprout in it, about 24 wide and 20 tall."),
         ("Parcel Trolley", "A small brass trolley stacked with parcels tied with cream ribbon, about 36 wide and 40 "
                            "tall."),
         ("Golden Sprout Statue", "A statue of a two-leaf sprout in polished gold on a green marble plinth with a small "
                                  "brass plaque that has nothing written on it, about 40 wide and 64 tall.")],
        "your Batch 2 picture `b02_07_floor09_soap_workshop_props.png` and `B4_floor10_herb_empire_hq_v2.png` from "
        "your expansion pack, the two rooms these pieces belong to.")

# ---------------------------------------------------------------- Round 2: the four top Sprouts (Set C)
# EXPANSION 4.4: the four top tiers are never rolled; each Sprout comes once, at a moment worth celebrating. Each is the
# Golden Sprout of Batch 2 in its tier's look (bible section 8), with that tier's sign on its badge.
SPROUT = ("a plump seed with a small two-leaf sprout growing from its top, floating in the air, exactly the same shape, "
          "size and pose as the golden sprouts in the attached visitors picture. Its two leaves are raised like little "
          "wings in frame 1 and lowered in frame 2. On the front of the seed is a small round badge")
add(6, "The four top Sprouts: Godly, Ungodly, Holy and Grailed", "b05_06_top_sprouts.png",
    "landscape 4:3", "about 1448×1086", "Yes", "C",
    "The four top visitors (design 0.5). They are never rolled: each comes once, at a big moment (after a Harvest "
    "Festival, a New Generation, a Big Bloom, the first Grailed tier-up). The game adds their glow and trail.",
    "8 frames: 4 visitors × 2 frames, each 32×32 art pixels, like the Batch 2 visitors. The badges are also cut out "
    "on their own.",
    "The rarity names are Lawson's (2026-11-28); design version 0.5 carries them. The look is the Art Director's "
    "(style bible section 8).",
    "An animation sheet of four small flying visitors for a cozy pixel-art idle game about a herb-growing tower. Each "
    "visitor is shown in two frames side by side, so the sheet has two rows of four cells: a visitor, its second "
    "frame, the next visitor, its second frame. " + GRID[0].upper() + GRID[1:] + ". The two frames of one visitor are "
    "the same size and sit in the same place in their cells, so they line up as a two-frame loop. SIZE: each visitor "
    "fits inside 32 by 32 big square pixels, exactly as big as the attached golden sprouts.\n\n"
    "All four are " + SPROUT + ". They are the four rarest visitors in the game, so each is dressed in the colours of "
    "a top rarity. " + LADDER.split('. ', 1)[1] + "\n\n"
    "Row 1:\n"
    "1 and 2. A seed and sprout of polished white gold with pale gold edges; its badge shows a tiny gold sunburst.\n"
    "3 and 4. A seed and sprout of glossy plum-black with a thin ruby-red rim around the seed; its badge shows a "
    "tiny eclipsed sun, a black disc ringed with ruby and gold.\n\n"
    "Row 2:\n"
    "5 and 6. A seed and sprout of shimmering pearl white with a soft sky-blue and rose sheen, floating on a small "
    "fluffy cloud; its badge shows a tiny round pearl.\n"
    "7 and 8. A seed of liquid shining gold whose two leaves have thin stripes of wood brown, leaf green, sapphire "
    "blue, amethyst, aurora teal and prism rose; its badge shows a tiny golden watering can.\n\n"
    "From a distance all four have the same shape as the golden sprout; only their colours and badges differ. "
    + NO_SIGNS_SPROUT + " " + NO_FX,
    extra="With this prompt also attach your Batch 2 picture `b02_01_visitors.png` and `ref_rarity_ladder.png` (in "
          "the reference zip), so the shape and the rarity colours match.")

# ---------------------------------------------------------------- Round 3: the Millpond (Set A)
# Bible v1.9, section 13 (field spots). The Millpond is Thymeford's fishing spot and the first field spot of all, so
# its scene is drawn so the later spots (Old Canal, Lagoon, Ice Hole) can be redressed from it.
POND_BG = ("BACKGROUND: transparent (PNG with alpha) above the far bank, where the sky would be, so the game can show "
           "its own sky. Everything below that line is fully painted.")
add(7, "The Millpond: the fishing spot of Thymeford", "b05_07_millpond_scene.png",
    "landscape 16:9", "about 1664×936", "Above the far bank", "A",
    "The first field spot (design 0.5): the player fishes here from the Field tab, and Otis the Otter fishes the "
    "overflow. The game draws the bobber, fish, ripples and splashes on the open water.",
    "1 scene at 360×200 art pixels. The mill wheel is also made on its own in image 8, to turn.",
    FLAG,
    "One wide side-view scene for a cozy pixel-art idle game: a small mill pond in the countryside on a warm summer "
    "evening, in the same world as the attached rooms and town. SIZE: the whole scene is exactly 360 big square "
    "pixels wide and 200 tall. Keep the edges straight: it is a rectangle, not a round picture.\n\n"
    "From back to front:\n"
    "- Along the top, the far bank: a soft green hedge with a few wildflowers, a weeping willow on the right whose "
    "branches hang toward the water, and on the left an old stone watermill with a terracotta roof and a big wooden "
    "water wheel about 64 across, half in the water. Above the far bank there is only empty background.\n"
    "- In the middle, the pond: calm teal water that fills most of the scene, with only a few gentle pale ripple "
    "lines. Keep the middle of the water plain and open, about from 60 to 300 across and from 90 to 170 down, "
    "because the game draws the fishing there.\n"
    "- On the right, a small wooden jetty on posts reaching from the near bank into the water, with a low stool on "
    "its end and a coil of rope beside it.\n"
    "- Along the bottom, the near bank: grass, a few round stones, clumps of reeds and cattails at both ends, and "
    "two lily pads with a pink flower floating near the left edge.\n\n"
    "No people, no animals, no fish and no boats in this scene: the game adds them. " + NO_FX,
    bg=POND_BG,
    extra="With this prompt also attach `B26_world1_parallax_layers.png` from your expansion pack, the town and "
          "countryside this pond belongs to.")

add(8, "Millpond pieces: the turning mill wheel and the near bank", "b05_08_millpond_pieces.png",
    "landscape 3:2", "about 1536×1024", "Yes", "A",
    "The pieces that bring the Millpond to life: the mill wheel turns, and the near bank is drawn in front of the "
    "fish and the helper.",
    "4 wheel frames at 64×64, a front strip at 360×40 and five loose pieces (two reed clumps, two lily pads, a "
    "little moored rowboat), all in art pixels.",
    FLAG,
    "A sheet of scene pieces for the mill pond you made for image 7 (its picture is attached, or earlier in this "
    "chat), for a cozy pixel-art idle game, laid out in three rows, " + GRID + ". Keep every piece in the same colours and style as the pond "
    "scene. SIZE: the sizes are in big square pixels; keep every piece at its size.\n\n"
    "Row 1: the wooden water wheel of the mill, seen from the side, in four frames of one slow turn, each frame the "
    "same size (64 wide and 64 tall) and in the same place in its cell. Between frames the wheel turns by a quarter "
    "of the gap between two paddles, so the four frames loop smoothly. Water drips from the paddles as plain pale "
    "blue drops touching the wheel.\n"
    "Row 2: the near bank as one long strip, exactly 360 wide and 40 tall: grass along the top edge with reeds, "
    "cattails and round stones, seen from the water side, transparent above the grass. It matches the bottom of the "
    "pond scene.\n"
    "Row 3: two clumps of reeds and cattails (about 24 wide and 36 tall), two lily pads, one with a pink flower "
    "(about 16 wide and 8 tall), and a small wooden rowboat tied to a post (about 56 wide and 24 tall), empty.\n\n"
    "No people, no animals and no fish. " + NO_FX,
    extra="With this prompt also attach the pond scene you made for image 7, `b05_07_millpond_scene.png`, so the "
          "pieces match it.")

# ---------------------------------------------------------------- Round 4: the rod and the fish (Set C)
add(9, "The fishing rod in eleven tiers, with the bobber and splashes", "b05_09_rods_bobber.png",
    "square 1:1", "about 1254×1254", "Yes", "C",
    "The rod the player fishes with (design 0.5). It starts as a Bamboo Rod and is upgraded through all eleven "
    "rarities; it is drawn reaching into the pond scene from the lower left, as if the player holds it.",
    "11 rods at 96×64, a bobber in 2 frames (8×10), a splash in 3 frames (24×16) and ripple rings in 3 frames "
    "(32×12), all in art pixels. The small rod icons for the menus are cut from these by hand.",
    FLAG,
    "A sheet of fishing gear for a cozy pixel-art idle game, laid out in four rows, " + GRID + ". SIZE: the sizes are "
    "in big square pixels; keep every piece at its size.\n\n"
    "Rows 1 to 3 hold eleven fishing rods, four per row (the last row of rods has three). Every rod is drawn the "
    "same way and the same size, about 96 wide and 64 tall: its handle and reel at the lower left, the rod rising in "
    "a straight diagonal to its tip at the upper right, and a short piece of fishing line hanging from the tip. Only "
    "the materials and the little ornament on the reel change, in this order, each grander than the one before:\n"
    "1. Common: pale bamboo with a cork handle and a plain tin reel.\n" + "\n".join(
        "%d. %s: a rod of %s on the reel." % (i + 2, n, d) for i, (n, d) in enumerate(TIERS[1:])) + "\n\n"
    + LADDER + "\n\n"
    "Row 4, the small pieces: a round fishing float, red on top and white below with a little stem, about 8 wide and "
    "10 tall, in two frames (sitting up, then dipping a little lower); a splash of pale blue water in three frames, "
    "about 24 wide and 16 tall (small, big, falling); and a flat oval ripple ring on the water in three frames, "
    "about 32 wide and 12 tall (small, wider, faint).\n\n"
    "No hooks shown, no fish and no hands. " + NO_SIGNS_EXOTIC + " " + NO_FX,
    extra="With this prompt also attach `ref_rarity_ladder.png` (in the reference zip), the eleven rarity badges in "
          "order.")

FISH = [
    ("Pebble Minnow", "a small slim minnow in grey-brown and cream with a speckled back"),
    ("Clover Perch", "a chubby perch in fresh green with stripes and little clover-shaped spots"),
    ("Bluebell Bream", "a deep round bream in sapphire blue with a silver belly and a row of pale bell-shaped spots"),
    ("Amethyst Gudgeon", "a plump gudgeon in amethyst purple with crystal-bright violet fins"),
    ("Golden Carp", "a big round carp of shining gold scales with a small sun-shaped mark on its side"),
    ("Aurora Trout", "a sleek trout in deep midnight blue with green-teal and violet aurora bands along its side"),
    ("Rainbow Koi", "a graceful koi with pearly prism scales in teal, rose and lavender and long flowing fins"),
    ("Sunburst Pike", "a long pike of polished white gold with short gold sunburst rays on its fins"),
    ("Eclipse Eel", "a curving plum-black eel with a thin ruby-red edge and a round black spot ringed in ruby and gold"),
    ("Pearl Sunfish", "a round flat sunfish of shimmering pearl white with pale sky-blue and rose sheen and cloud-white "
                      "fins"),
    ("Grandpa Gill", "a big, very old and kind carp of liquid shining gold with long white whisker barbels, bushy "
                     "white eyebrows and thin stripes of the ten earlier colours braided along its fins"),
]
add(10, "The Millpond's eleven fish", "b05_10_millpond_fish.png",
    "landscape 3:2", "about 1536×1024", "Yes", "C",
    "The eleven fish of the Millpond, one per rarity (design 0.5). Each catch shows its fish with a short reveal, "
    "writes it in the Fish Log and lets it go again.",
    "11 fish at 48×48 art pixels (content inside 44×44). First-pass names: " + ", ".join(f[0] for f in FISH) + ".",
    FLAG,
    "Eleven fish icons for a cozy pixel-art idle game, in three rows of four cells (the last cell stays empty), "
    + GRID + ". Each fish is seen from the side, swimming to the right, chunky and friendly with a big round eye and "
    "a happy face, drawn like the attached currency icons, with a golden-yellow highlight on its upper left. SIZE: "
    "each fish fits inside a square of 44 by 44 big square pixels.\n\n"
    "They come in rarity order, from plain to dazzling. " + LADDER + "\n\n"
    + "\n".join("%d. %s." % (i + 1, d[0].upper() + d[1:]) for i, (_, d) in enumerate(FISH)) + "\n\n"
    "No hooks, no water, no plates and no food: every fish is alive and well. " + NO_SIGNS + " " + NO_FX,
    extra="With this prompt also attach your Batch 2 picture `b02_02_currency_icons.png` and `ref_rarity_ladder.png` "
          "(in the reference zip), so the fish match the icons and the rarity colours.")

# ---------------------------------------------------------------- Round 5: Otis the Otter (Set B)
add(11, "Otis the Otter: the fishing helper", "b05_11_otis_otter.png",
    "landscape 3:2", "about 1536×1024", "Yes", "B",
    "Otis fishes the overflow (design 0.5): when the player's store of casts is full, he uses the cast that would "
    "have been wasted. He sits on the end of the Millpond jetty.",
    "6 poses in 48×48 frames with the feet on row 44.",
    FLAG,
    "A character animation sheet for a cozy pixel-art idle game: ONE character in six poses, in two rows of three "
    "cells, " + GRID + ". The same face, outfit, colours, size and proportions in every pose, exactly like the "
    "attached animation sheet reference. SIZE: about 40 big square pixels tall when sitting, ears included, with "
    "wide empty space around every pose. Feet or tail in each row rest on the same baseline.\n\n"
    "THE CHARACTER: Otis, a cheerful round river otter with glossy brown fur, a cream face and belly, small round "
    "ears, bright black eyes and white whiskers, wearing a small straw hat with a green band and a green spotted "
    "neckerchief. He holds a short bamboo fishing rod with a plain tin reel. He sits on the end of a wooden jetty, "
    "but draw only him, not the jetty.\n\n"
    "Row 1: (1) sitting relaxed, the rod resting across his lap, smiling. (2) the same pose with eyes closed in a "
    "happy blink. (3) casting: both paws swing the rod forward, the line flying out.\n"
    "Row 2: (4) reeling in: leaning back a little, both paws on the rod and the reel, focused. (5) cheering: both "
    "paws up, the rod held high in one, mouth open in delight. (6) holding a small grey-brown fish gently in both "
    "paws at chest height, about to let it go back into the water, smiling at it.\n\n"
    "Nothing is held up to his face. " + NO_FX,
    cast=True,
    ref="Use the attached animation sheet and the lineup with a robot in it for style only (pixel size, outline, "
        "shading, colours). Do not copy their characters.")

# ---------------------------------------------------------------- Round 6: the Tackle Box in eleven tiers (Set D)
TACKLE = ("a small fishing tackle box: a sturdy hinged box with a carry handle on the lid and a clasp at the front, "
          "about 64 big square pixels wide and 48 tall, the same size and shape for every rarity. Each is shown twice "
          "side by side: closed, and open with the lid tipped back and a fold-out tray of round floats and spools of "
          "line showing inside, with a soft gleam of treasure under the tray")


def tackle(n, first, last, title):
    tiers = TIERS[first - 1:last]
    rows = []
    for i, (name, look) in enumerate(tiers):
        if name == 'Common':
            rows.append("%d. Common: a box of %s and a plain iron latch for its clasp." % (first + i, look))
        else:
            rows.append("%d. %s: a box of %s; that ornament is its clasp." % (first + i, name, look))
    last_row = " The last row holds one box, closed then open." if len(tiers) % 2 else ""
    signs = NO_SIGNS_EXOTIC if first <= 7 <= last else NO_SIGNS
    add(n, title, "b05_%02d_tackle_boxes_%d_%d.png" % (n, first, last),
        "landscape 3:2", "about 1536×1024", "Yes", "D",
        "Tackle Boxes are the fishing crates (design 0.5): a chest of the fish's tier minus three, plus one fishing "
        "extra. They open with the same reveal as the chests, so each tier needs its look.",
        "%d boxes × 2 (closed and open), 64×48 art pixels each." % len(tiers),
        "The rarity names are Lawson's (2026-11-28); design version 0.5 carries them. The look is the Art Director's.",
        "Tackle boxes for a cozy pixel-art idle game, one per rarity, %d rarities in %d rows, " % (
            len(tiers), (len(tiers) + 1) // 2) + GRID + ". Each is " + TACKLE + ". Draw them like the attached "
        "chests: chunky, seen from the front and a little above, with a golden-yellow highlight on the upper left.\n\n"
        + LADDER + " Each box is grander than the one before; only the materials, trim and the little ornament change:"
        "\n" + "\n".join(rows) + "\n\n"
        "Two boxes per row, closed then open, so each row holds four cells." + last_row + " No fish, no hooks and no "
        "writing. " + signs + " " + NO_FX,
        extra="With this prompt also attach `ref_rarity_ladder.png` (in the reference zip), the eleven rarity badges "
              "in order.")


tackle(12, 1, 6, "Tackle Boxes: Common to Mythic")
tackle(13, 7, 11, "Tackle Boxes: Exotic to Grailed")

ROUNDS = [
    (1, "Floor Improvements for Thymeford", "A", [1, 2, 3, 4, 5], "Needed first: Phase 2b step 2"),
    (2, "The four top Sprouts", "C", [6], "Phase 2b step 1"),
    (3, "The Millpond", "A", [7, 8], "Phase 2b step 3, fishing"),
    (4, "The rod and the fish", "C", [9, 10], "Phase 2b step 3"),
    (5, "Otis the Otter", "B", [11], "Phase 2b step 3"),
    (6, "Tackle Boxes", "D", [12, 13], "Phase 2b step 3"),
]
EXTRA_ROUNDS = {1, 2, 3, 4, 6}
SETS = {
    "A": ("Scenes", ["B4_floor04_garden_shed_nursery_v2.png", "B4_floor_frame_shell.png"]),
    "B": ("People", ["B22_character_animation_sheet.png", "B21_manager_lineup_2.png"]),
    "C": ("Plants and items", ["B24_plant_growth_stages.png", "B23_exotic_plants.png"]),
    "D": ("Chests and cards", ["b01_11_chest_opening_frames.png", "B25_card_layout_mockup.png"]),
}
assert sorted(n for r in ROUNDS for n in r[3]) == list(range(1, len(P) + 1))

FIX = [
    ("Soft, blurry or painted instead of crisp pixels",
     "Redo the same image as true pixel art: big hard-edged square pixels, flat colours, no blur, no gradients, no anti-aliasing. Keep the same layout and content."),
    ("Small pixels in some places and big ones in others",
     "Redo with one pixel size across the whole image, matching the reference images."),
    ("A background or floor was painted in where it should be transparent",
     "Same image, but on a flat solid magenta #FF00FF background with nothing else behind the objects."),
    ("Things touch each other or are cut off",
     "Same image, but make every item smaller with clear empty space around each one. Nothing may touch another item or the edge."),
    ("Text, letters or numbers appear",
     "Same image with all text, letters and numbers removed. Leave those areas plain."),
    ("Sparkles, glints, stars, music notes or dots appear where they should not",
     "Same image with every sparkle, glint, star, music note, light ray and floating dot removed. Keep everything else."),
    ("A room piece is drawn much bigger than its size",
     "Redo with the same pieces, drawn at the sizes given: small pieces about 24 big square pixels, medium about 40, showpieces about 64 wide, with lots of empty space around each."),
    ("The pond scene is not a wide rectangle, or the sky is painted",
     "Redo the same pond as one rectangle exactly 360 big square pixels wide and 200 tall, with nothing painted above the far bank."),
    ("The open water in the middle of the pond is busy",
     "Same scene, but keep the middle of the pond plain calm water with only a few gentle ripple lines."),
    ("Fish, a person or an animal appears in the pond scene",
     "Same scene with every fish, person and animal removed."),
    ("A rod, fish or box does not climb in grandeur, or two look the same",
     "Redo with every item clearly grander than the one before it, in the colours of its rarity in the attached badges."),
    ("A fish is shown dead, on a plate or on a hook",
     "Redo that fish alive and swimming, with no hook, plate or food anywhere."),
    ("A cross, halo, wings or other religious sign appears",
     "Same piece with that sign removed and nothing in its place except the ornament the description names."),
    ("Steam, smoke or something held to a face appears",
     "Same image, but remove all steam, smoke and mist, and keep every item at chest height or lower, away from the face."),
    ("A leaf appears on the bales of stalks",
     "Same piece, but only straight pale stalks tied with rope: no leaves anywhere on it."),
    ("Otis changes between poses",
     "Redo the sheet. Every pose must show the exact same otter as pose 1: same face, hat, neckerchief, colours and size."),
    ("Wrong number of items",
     "Redo with exactly the number of items, rows and columns listed in the prompt."),
    ("Light comes from the right",
     "Same image with the light coming from the upper left."),
    ("Too busy or too detailed",
     "Same image, simpler: fewer details, bigger shapes, only 3 to 4 flat tones per material."),
    ("No zip came with the picture",
     "Please also give me the zip: the sheet as exact pixel art, each item as a true-size transparent PNG, and a slices.json."),
]

if __name__ == '__main__':
    L = []
    w = L.append
    w("# Production Asset Batch 5: Floor Improvements, the top Sprouts and fishing")
    w("")
    w("Part of the [Style Bible](STYLE_BIBLE.md). Batch revision: **1**. Style suffix version: **v1**. Hemp guards "
      "version: **v1**. Written by `tools/build_asset_batch_05.py`, which copies the suffix and guards word for word "
      "from section 21 of the bible. Never edit this file by hand.")
    w("")
    w(f"**{len(P)} images in {len(ROUNDS)} rounds.** The first art for design 0.5's long game, in the order the build "
      "needs it (ROADMAP section 3, Phase 2b steps 1 to 3): three Floor Improvement props for each of Thymeford's ten "
      "rooms, the four top Sprouts, and everything for fishing at the Millpond (the pond, its mill wheel and near "
      "bank, the rod in eleven rarities, eleven fish, Otis the Otter and the Tackle Box in eleven rarities).")
    w("")
    w("Sizes and rules for the new families are in style bible v1.9, sections 3 and 13. Names are first-pass names "
      "from design 0.5's EXPANSION.md, or the Art Director's where it has none; each prompt describes a look, not a "
      "name, so the Writer can rename anything.")
    w("")
    w("## How to do it on your phone")
    w("")
    w("The easiest way is the **master files**, as in Batch 4. ChatGPT takes at most 20 attachments, so the batch "
      "comes in two parts. Part 1 is images 1 to 6 (room pieces and the top Sprouts): attach "
      "`Sprout_Tower_Batch5_Part1_Master.md` and the pictures in `Sprout_Tower_Batch5_Part1_References.zip` to one new "
      "ChatGPT chat and type **next** between images. Part 2 is images 7 to 13 (fishing): the same with "
      "`Sprout_Tower_Batch5_Part2_Master.md` and `Sprout_Tower_Batch5_Part2_References.zip`, in a second new chat. "
      "All four files are in the project files, `art/batch05/master/`. If a chat gets full, start a new one with the "
      "same files and type **start at image N**. Image 8 builds on the pond ChatGPT makes for image 7 in the same "
      "chat, so it needs nothing more; only if you start a new chat at image 8, attach your image 7 picture too.")
    w("")
    w("1. Each round is **one new ChatGPT chat**.")
    w("2. At the start of a round, **attach that round's two reference images** (listed below) and paste the round's "
      "first prompt in the same message.")
    w("3. Then paste the round's other prompts **one at a time, in the same chat**. Most prompts in this batch need "
      "one more picture as well, named in bold at the top of the prompt.")
    w("4. Each prompt is one grey box. Copy the whole box, change nothing.")
    w("5. Upload the zip as well as the picture. If ChatGPT makes no zip, the picture alone is fine.")
    w("6. Save each picture as **PNG, original size**. No screenshots, no JPG, no cropping or resizing.")
    w("7. Upload the results in number order, or tell me which number each one is.")
    w("")
    w("### The reference sets")
    w("")
    w("| Set | For | Attach these two images |")
    w("|---|---|---|")
    for k in sorted({s for _, _, s, _, _ in ROUNDS}):
        name, files = SETS[k]
        w(f"| **{k}** | {name} | " + " and ".join(f"`{f}`" for f in files) + " |")
    w("")
    w("All four sets are from your expansion pack and your Batch 1 pictures, the same as before.")
    w("")
    w("### Extra pictures")
    w("")
    w("| Prompt | Also attach |")
    w("|---|---|")
    for p in P:
        if p['att']:
            w(f"| {p['n']} | " + " and ".join(f"`{f}`" for f in p['att']) + " |")
    w("")
    w("The `b01_` and `b02_` pictures are your own from Batches 1 and 2, and `b05_07_millpond_scene.png` is the pond "
      "you make for image 7. `ref_rarity_ladder.png` is made from the eleven cleaned rarity badges, so the new pieces "
      "match what is in the game. A copy of every picture except your image 7 is in the reference zips.")
    w("")
    w("### The rounds")
    w("")
    w("| Round | Theme | Attach | Prompts | Priority |")
    w("|---|---|---|---|---|")
    for r, theme, s, ns, pri in ROUNDS:
        att = f"Set {s}" + (" plus extra pictures" if r in EXTRA_ROUNDS else "")
        w(f"| {r} | {theme} | {att} | {', '.join(str(n) for n in ns)} | {pri} |")
    w("")
    w("### All prompts at a glance")
    w("")
    w("| # | Image | File name | Shape | Transparent |")
    w("|---|---|---|---|---|")
    for p in P:
        w(f"| {p['n']} | {p['title']} | `{p['fname']}` | {p['shape']} | {p['transparent']} |")
    w("")
    w("---")
    for r, theme, s, ns, pri in ROUNDS:
        w("")
        w(f"## Round {r}: {theme}")
        w("")
        name, files = SETS[s]
        hdr = f"**New chat. Attach Set {s}:** " + " and ".join(f"`{f}`" for f in files) + "."
        if r in EXTRA_ROUNDS:
            hdr += " **Some prompts in this round need more pictures as well.** Each one is named in bold at its top."
        w(hdr)
        for n in ns:
            p = P[n - 1]
            w("")
            w(f"### Prompt {p['n']}: {p['title']}")
            w("")
            if p['att']:
                w("**Attach with this prompt:** " + " and ".join(f"`{f}`" for f in p['att']))
                w("")
            w(f"- **File name:** `{p['fname']}`")
            w(f"- **Shape and size:** {p['shape']}, {p['size']} (any size ChatGPT gives at this shape is fine)")
            w(f"- **Transparent background:** {p['transparent']}")
            w(f"- **Purpose:** {p['purpose']}")
            w(f"- **Parts we cut from it:** {p['breakdown']}")
            w(f"- **Name flag:** {p['flag']}")
            w("")
            w("```text")
            w(p['prompt'])
            w("```")
        w("")
        w("---")
    w("")
    w("## If a result is off")
    w("")
    w("Send the matching sentence in the same chat.")
    w("")
    w("| What you see | Send this |")
    w("|---|---|")
    for a, b in FIX:
        w(f"| {a} | `{b}` |")
    w("")
    w("## What happens after you upload")
    w("")
    w("1. Each image is checked against Gate A of the style bible, and its size is measured against the size the "
      "prompt asked for. If one needs a redo, you get its number and the exact sentence to send.")
    w("2. Accepted images go through the clean-up route and become game-size sprites. The room pieces are placed in "
      "their rooms by hand, with a mock-up of each room.")
    hemp_ns = [p['n'] for p in P if 'HEMP' in p['prompt']]
    w("3. Every image with hemp in it (prompts " + ", ".join(str(n) for n in hemp_ns) + ") is checked with the "
      "five-question hemp review.")
    w("")
    open(OUT, "w", encoding="utf-8").write("\n".join(L))
    print("prompts", len(P), "chars", sum(len(p['prompt']) for p in P))
    for p in P:
        print(p['n'], len(p['prompt']), p['fname'], p['att'])
