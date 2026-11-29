#!/usr/bin/env python3
"""Builds ASSET_BATCH_05B.md: the arrivals kit of design 0.6 (docs/design/ARRIVALS.md, section 12.3).

The Phase 1 build needs this art before Batch 6's content, so it is written as Batch 5B and keeps the numbers of
Batches 6 to 14 (ROADMAP section 5 uses them). Sizes are in style bible v2.0, section 3; the chest stage and feature
cards in section 15, the entrance props in section 13, the arrival sprout in section 19. The chest stage is not on
ARRIVALS' list, but its section 9.2 asks for "a full stage backdrop with a spotlight" and the chest fix is in Phase 1
now, so it comes first. The sprout arrow, spotlight ring, ribbons, badges and panels are hand-built UI (section 16),
the fireflies are hand-made particles, and dusk and dawn are band tables and tints (section 14): none is prompted.

Usage: python3 build_asset_batch_05b.py ../ASSET_BATCH_05B.md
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
PIP_REF = ("Use the attached Pip picture for Pip's look and keep Pip exactly as drawn there. Use the other reference "
           "images attached in this chat for style only (pixel size, outline, shading, colours).")
CAST = "CAST: characters invented for this game, not based on any real person or any existing cartoon character."
GRID = "evenly spaced, each in its own cell, nothing touching or overlapping, nothing cut off by the edge"
NO_FX = ("No sparkles, glints, light rays, motion lines, music notes, stars or floating dots anywhere in the image. "
         "The game adds those.")
FILES = ("FILES: after the image, please also give me a zip file with (1) the sheet as exact pixel art, every art pixel "
         "the same whole number of image pixels, (2) each item, frame or layer as its own transparent PNG at true size, "
         "one image pixel per art pixel, and (3) a slices.json that names each item and gives its box on the sheet. "
         "If you cannot make the zip, the image alone is fine.")
FLAG = ("Names are first-pass names from design version 0.6 (ARRIVALS.md); the Writer may rename them. Each look is "
        "described, not named, so a rename is fine.")
SIZES = "SIZE: the sizes are in big square pixels; keep every piece at its size."
NO_WRITING = "Nothing written anywhere: no letters, numbers or words on any board, note, label or packet. "

P = []


def add(n, title, fname, shape, size, transparent, refset, purpose, breakdown, flag, body, bg=BG_T,
        cast=False, ref=REF, extra=None):
    assert n == len(P) + 1, 'prompts must be numbered in order'
    parts = [ref, body]
    if cast:
        parts.append(CAST)
    parts += [STYLE, bg, f"Image shape: {shape}.", FILES]
    text = "\n\n".join(parts)
    # the design word list (GDD 2.3): planter, never the three-letter word; sprout, shoot or bloom, never the other one
    assert not re.search(r'\bpots?\b|\bbuds?\b|\bweeds?\b|\bstrains?\b', text, re.I), f'prompt {n} breaks GDD 2.3'
    # never in a sprite (Lawson, 2026-11-26; hemp art rules; EXPANSION section 14)
    assert not re.search(r'\bmortar|\bpipes?\b|\bcigar|\bsteam\b(?! )|mushroom|\bcrack|dynamite|explosive|\bhalo\b(?! above)',
                         body.replace('no steam', '').replace('No steam', ''), re.I), n
    P.append(dict(n=n, title=title, fname=fname, shape=shape, size=size, transparent=transparent, refset=refset,
                  purpose=purpose, breakdown=breakdown, flag=flag, extra=extra, prompt=text, bg=bg,
                  att=re.findall(r'`([^`]+\.png)`', extra or '')))


# ---------------------------------------------------------------- Round 1: the chest stage (Set A)
# ARRIVALS 9.2: a tap on the pile pushes the whole view in to 2x on a stage backdrop. Bible v2.0 section 15: built
# from pieces around the view, so a phone, a 1080p and a 1440p view all fit. Tall pieces are 300, the floor 60: at 2x
# a 1080p view shows 480x270 of the world, a 1440p view 640x360, a phone about 195x400; the game fills above the
# valance with the drape's darkest colour.
add(1, "The chest stage: a small theatre for opening chests", "b05b_01_chest_stage.png",
    "landscape 3:2", "about 1536×1024", "Yes", "A",
    "A tap on the chest pile pushes the whole view in to 2× on this little stage, where the chest is tapped open and "
    "its cards are revealed (design 0.6, ARRIVALS 9.2). The game builds the stage from these pieces around the screen, "
    "so it fits a phone and every PC size.",
    "7 pieces: back drape 64×300, left and right curtains 96×300, stage floor 64×60, valance 64×20, lantern garland "
    "64×24 and rug 128×24 art pixels. The drape, floor, valance and garland repeat sideways.",
    FLAG,
    "A kit of pieces for a small, cosy theatre stage where treasure chests are opened, for a cozy pixel-art idle game "
    "about a herb-growing tower. The game builds the stage from these pieces around the screen, so each piece is drawn "
    "on its own, laid out in two rows, " + GRID + ". " + SIZES + "\n\n"
    "Row 1, three tall pieces:\n"
    "1. The back drape: a tall strip of deep plum velvet curtain hanging in soft vertical folds, 64 wide and 300 tall. "
    "Its left and right edges match exactly, so copies placed side by side join without a seam. Its top 20 rows are "
    "the plain darkest plum.\n"
    "2. The left curtain: a swag of the same plum velvet drawn back to the left and tied with a thick gold rope and "
    "tassel at about half its height, 96 wide and 300 tall, with a straight left edge.\n"
    "3. The right curtain: the same swag drawn back to the right, with a straight right edge, lit the same way from the "
    "upper left.\n\n"
    "Row 2, four short pieces:\n"
    "4. The stage floor: warm wooden planks seen from the front and a little above, with a rounded front edge, 64 wide "
    "and 60 tall, joining side by side without a seam.\n"
    "5. The valance: a short pelmet of the same plum velvet with a scalloped bottom edge and a gold fringe, 64 wide and "
    "20 tall, joining side by side without a seam.\n"
    "6. A lantern garland: one dipping loop of string with three small round warm-yellow paper lanterns, 64 wide and "
    "24 tall, joining side by side without a seam.\n"
    "7. A round woven rug in cream, rose and lavender, seen from the front so it is a flat oval, 128 wide and 24 tall. "
    "The chest stands on it.\n\n"
    "No chest, no people, no animals. " + NO_WRITING + "No spotlight, light beams or glow: the game adds the light. "
    + NO_FX,
    extra="With this prompt also attach `B15_chest_opening_moment.png` from your first reference pack, for the mood "
          "of a chest opening.")

# ---------------------------------------------------------------- Round 2: bar and widget icons (Set C)
# ARRIVALS 12.3 item 1 (Learn's sprout lightbulb exists). Bible v2.0: bar and widget icons at 32 and 24, each size
# drawn on its own. The Replant tab uses the compost heap icon of image 4; the Seasons wheel replaces it when the
# Harvest Festival arrives. The Seedling is the bar's placeholder for the next tab (ARRIVALS 6.3).
ICONS = [
    ("The Map", "a wooden signpost with two pointing boards, standing in a small tuft of grass"),
    ("The chest pile", "three small closed treasure chests stacked in a pile: a wooden one with iron bands on top of "
                       "a copper one and a silver one"),
    ("The Morning Basket, empty", "a round woven willow basket with a tall handle and a cream and rose checked cloth "
                                  "tucked into it, empty"),
    ("The Morning Basket, full", "the same basket heaped with herb bunches, a small seed packet and a gold coin "
                                 "stamped with a two-leaf sprout"),
    ("The buy dial", "a round brass dial knob with four notches around its rim and a pointer, and a small green arrow "
                     "pointing up beside it"),
    ("The Gem Shop", "a small shop awning in gold and cream stripes over a plum velvet cushion holding three bright "
                     "green faceted gems"),
    ("The Seasons wheel", "a round wreath of four leaves around a small sun: a spring green leaf, a summer gold leaf, an "
                          "autumn orange leaf and a pale winter blue leaf"),
    ("The Seedling", "one plump light-brown seed resting in a small mound of dark soil, with a tiny pale shoot just "
                     "peeking out"),
]
add(2, "Bar and widget icons: Map, chest pile, Morning Basket, buy dial, Gem Shop, Seasons, Seedling",
    "b05b_02_bar_widget_icons.png", "landscape 3:2", "about 1536×1024", "Yes", "C",
    "The icons for the new bottom bar and the screen's edges (design 0.6, ARRIVALS 3.2 and 3.3): the Map tab, the "
    "chest pile, the Morning Basket, the buy dial, the Gem Shop, the Seasons tab and the Seedling that stands for the "
    "next tab to come.",
    "8 icons, each at 32×32 and at 24×24 art pixels (16 pieces). The 16 pixel sizes are drawn by hand.",
    FLAG,
    "A sheet of user-interface icons for a cozy pixel-art idle game about a herb-growing tower, drawn like the attached "
    "icon sheet: one simple, bold object each, seen from slightly above, easy to recognise when very small, with a "
    "golden-yellow highlight on its upper left. Each icon is drawn twice, side by side: first at 32 by 32 big square "
    "pixels, then again at 24 by 24, the smaller one simpler with fewer details. Four rows of four cells, two icons per "
    "row, " + GRID + ". " + SIZES + "\n\n"
    + "\n".join("%d. %s: %s." % (i + 1, a, b) for i, (a, b) in enumerate(ICONS)) + "\n\n"
    + NO_WRITING + NO_FX,
    extra="With this prompt also attach your Batch 1 picture `b01_17_ui_icons.png`, so the new icons match the menu "
          "icons already in the game.")

# ---------------------------------------------------------------- Round 3: Pip and the arrival sprout (Set B)
# ARRIVALS 4.1 (Herald and Sprout beats) and 5 rule 8 (Pip peeks out holding a seed packet while an arrival waits).
# Bible v2.0 section 19: the seed turns in drawn frames, never a rotated sprite; the leaf burst is recoloured by
# palette swap, so it is drawn in leaf green.
add(3, "Pip with the seed packet, and the arrival sprout", "b05b_03_pip_seed_sprout.png",
    "landscape 3:2", "about 1536×1024", "Yes", "B",
    "Every new feature arrives the same way (design 0.6, ARRIVALS 4.1): Pip tosses a seed from a seed packet, the seed "
    "lands, a shoot comes up and opens into the new button with a burst of leaves. While an arrival waits, Pip peeks out "
    "holding the packet.",
    "3 Pip poses at 48×48 (planter shared with the Batch 2 Pip), the seed packet 16×20, the seed 12×12 in 4 frames, the "
    "shoot 32×32 in 5 frames and the leaf burst 32×32 in 4 frames, all in art pixels.",
    "Pip's name and role are from the game design document. The rest are first-pass names from design version 0.6.",
    "An animation sheet for a cozy pixel-art idle game about a herb-growing tower, laid out in three rows, " + GRID + ". "
    + SIZES + "\n\n"
    "Row 1: Pip, the little seedling guide in the attached Pip picture, exactly as drawn there: the same plump "
    "light-brown bean body in its small terracotta planter, the green two-leaf sprout on top, big round dark eyes, rosy "
    "cheeks and tiny leaf-shaped arms, the same size as there, about 48 tall with the planter. Three new poses:\n"
    "1. Holding a small seed packet up proudly in both leaf-arms, smiling.\n"
    "2. Peeking over the rim of the planter, only the top of the head, the eyes and the sprout showing, with one "
    "leaf-arm holding the seed packet up beside the head.\n"
    "3. Tossing a seed: one leaf-arm flung forward and up, a small seed just leaving it, the packet held in the other "
    "arm, mouth open in a cheerful shout.\n\n"
    "Row 2:\n"
    "4. The seed packet on its own, about 16 wide and 20 tall: a small cream paper packet with a green band across the "
    "top, a folded top edge and a picture of a two-leaf sprout on its front.\n"
    "5. One plump light-brown seed, about 12 by 12, in four frames as it turns over in the air, a quarter turn each "
    "frame, every frame the same size and in the same place in its cell.\n\n"
    "Row 3:\n"
    "6. A shoot coming up from the ground in five frames, each 32 by 32, in the same place in every cell: a small mound "
    "of dark soil with a seed half buried in it; the soil bulges and a pale curled shoot pokes out; the shoot rises, "
    "still curled; it straightens with two small closed leaves; the two leaves open wide.\n"
    "7. A leaf burst in four frames, each 32 by 32: a ring of small round fresh-green leaves bursting out from the "
    "centre: tight, opening, wide, then scattered and smaller. Round leaves only, never a fan-shaped leaf.\n\n"
    "Nothing is held up to Pip's face. " + NO_WRITING + NO_FX,
    cast=True, ref=PIP_REF,
    extra="With this prompt also attach your Batch 2 picture `b02_09_pip_guide.png`, so Pip stays exactly the same.")

# ---------------------------------------------------------------- Round 4: the compost heap and the Season ornament (Set C)
# ARRIVALS 6.3 (the Replant Seedling is a heap in five stages) and 9.3 (the ceremony: fireflies over the heap, a
# "Season" title card). Bible v2.0: heap prop 64x48 and icon 32x32; the ornament 176x56 with a plain band for text.
add(4, "The compost heap in five stages, and the Season title ornament", "b05b_04_compost_heap_season.png",
    "landscape 3:2", "about 1536×1024", "Yes", "C",
    "The compost heap stands beside the tower and grows as a Replant comes closer; it is also the Replant tab's icon. "
    "At the Replant ceremony fireflies gather over it and a title card reads \"Season 2\" (design 0.6, ARRIVALS 6.3 "
    "and 9.3).",
    "5 heap stages at 64×48 and 5 at 32×32, and the title ornament at 176×56 with a plain band about 128×16, all in "
    "art pixels. The fireflies are made by hand.",
    FLAG,
    "A sheet for a cozy pixel-art idle game about a herb-growing tower, laid out in three rows, " + GRID + ". " + SIZES
    + "\n\n"
    "Row 1: a garden compost heap in five stages, each 64 wide and 48 tall, standing on the same ground line, seen from "
    "the front and a little above, in the same warm wood and terracotta as the attached tower pieces. It is a low "
    "wooden slatted bin, open at the front, with a small garden fork leaning on its side in every stage:\n"
    "1. Nearly empty: a few fallen leaves and a little soil at the bottom.\n"
    "2. A low pile of autumn leaves, grass clippings and vegetable peels.\n"
    "3. The pile reaches the top of the slats.\n"
    "4. Heaped above the slats, its top turning into dark crumbly soil.\n"
    "5. A big rounded heap of rich dark soil with a few golden leaves on it and a small green two-leaf sprout growing "
    "from its peak. It looks ready.\n"
    "It is clean, cosy and earthy: no steam, no smoke, no flies, nothing rotten.\n\n"
    "Row 2: the same five stages as small icons, each 32 by 32, simpler, seen from the same angle.\n\n"
    "Row 3: a title ornament for a \"new season\" card, 176 wide and 56 tall: a cream ribbon banner with folded ends, a "
    "warm rising sun half showing behind its top edge, a sprig of herbs and a small sheaf of golden wheat at each end, "
    "and gold trim. The middle of the ribbon is plain cream, about 128 wide and 16 tall, for the game's own words.\n\n"
    + NO_WRITING + NO_FX,
    extra="With this prompt also attach `B20_tower_parts.png` from your expansion pack: the heap stands beside this "
          "tower.")

# ---------------------------------------------------------------- Round 5: feature card pictures (Set D)
# ARRIVALS 4.1 and 12.3 item 5. Bible v2.0 section 15: 108x100, one object or small still life, transparent like the
# plant card pictures; the game draws the two-band backdrop in the feature's ramp and the Common frame without its badge.
FEATURES = [
    ("Managers", "warm wood brown", "a straw gardener's hat with a green band hanging on a wooden peg, above a small "
                                    "brass desk bell and a clipboard with a gold star stamped on it"),
    ("Plants", "fresh leaf green", "three small herb planters in a row (basil, mint and lavender) with a seed packet "
                                   "leaning against them"),
    ("Goals", "sky blue", "a small wooden noticeboard with three plain cream notes pinned to it, a green tick on one, "
                          "and a red ribbon rosette pinned in its corner"),
    ("Trophies", "gold", "a golden trophy cup whose two handles are shaped like two-leaf sprouts, on a small wooden "
                         "plinth with a blank brass plate"),
    ("Skills", "lavender", "a small young tree with three branches, each ending in a round wooden badge: one with a "
                           "green gardening glove, one with a woven basket and one with a brass cog"),
    ("Replant", "terracotta orange", "a wooden compost bin heaped with rich dark soil, a small green sprout growing "
                                     "from its top and a hand trowel stuck in beside it"),
    ("Research", "teal", "an open notebook with sketches of leaves and seeds, a brass magnifying glass lying on it, "
                         "and a small glass lightbulb with a green sprout inside standing beside it"),
    ("Heirlooms", "rose pink", "an old hand trowel with a carved wooden handle and a polished brass blade, resting on "
                               "a small rose velvet cushion with gold tassels"),
    ("The Map", "sage green", "a folded parchment map showing a dotted path between a tiny tower, a pond and a hill, "
                              "with a little wooden signpost standing beside it"),
]
add(5, "Feature card pictures for the big arrivals", "b05b_05_feature_cards.png",
    "square 1:1", "about 1254×1254", "Yes", "D",
    "When a big feature arrives (a new tab, Replant, the Map), the game shows a card with its picture, its name and one "
    "line (design 0.6, ARRIVALS 4.1). These are those pictures, in the Common frame without its badge.",
    "9 pictures at 108×100 art pixels, like the plant cards.",
    FLAG,
    "Nine card pictures for a cozy pixel-art idle game about a herb-growing tower, in three rows of three, "
    + GRID + ". Each picture is 108 big square pixels wide and 100 tall, the size of the card pictures in the attached "
    "card layout and of the attached card pictures, and is one clear object or a small still life, centred, chunky and "
    "easy to read, drawn like those card pictures. The game puts each one on a backdrop in its own colour, so give "
    "each a touch of that colour and keep it clear against it.\n\n"
    + "\n".join("%d. %s (its colour is %s): %s." % (i + 1, a, c, b) for i, (a, c, b) in enumerate(FEATURES)) + "\n\n"
    "No people and no animals. " + NO_WRITING + NO_FX,
    extra="With this prompt also attach `ref_card_pictures.png` (in the reference zip), three card pictures already in "
          "the game, so the size and look match.")

# ---------------------------------------------------------------- Round 6: the entrance props (Set A)
# ARRIVALS 9.7, bible v2.0 section 13: each door puts a prop at the tower's entrance when it arrives. They can ship
# after the rest, so they come last. The compost heap of image 4 is the Replant door's prop.
add(6, "The entrance props: one for each door", "b05b_06_entrance_props.png",
    "landscape 3:2", "about 1536×1024", "Yes", "A",
    "Each door of the game puts a small prop at the tower's entrance when it arrives, so the ground floor shows what the "
    "player has unlocked (design 0.6, ARRIVALS 9.7). A tap on a prop opens its door.",
    "6 props from 20×20 to 40×48 art pixels, placed by hand either side of the entrance; the lamp goes in the attic "
    "window.",
    FLAG,
    "Six small decorations for the entrance of a cozy herb-growing tower, for a cozy pixel-art idle game, in two rows of "
    "three, " + GRID + ". Each is seen from the front and a little above, drawn in the same warm wood, cream brick, "
    "terracotta and brass as the attached tower pieces, and stands on a flat street unless its description says "
    "otherwise. " + SIZES + "\n\n"
    "1. A small wooden wall shelf on two curly brackets holding three brown paper parcels tied with string, about 32 "
    "wide and 28 tall.\n"
    "2. A noticeboard on two wooden legs with a tiny pitched roof, three plain cream notes pinned to it, about 32 wide "
    "and 44 tall.\n"
    "3. A small wooden seed cabinet with many little drawers, each with a brass knob, and a seed packet leaning on top, "
    "about 32 wide and 40 tall.\n"
    "4. A short glass-fronted wooden shelf with two small gold cups and a ribbon rosette inside, about 40 wide and 32 "
    "tall.\n"
    "5. A small brass desk lamp with a green shade, lit, beside an open book on a tiny desk, about 20 wide and 20 tall. "
    "It will sit inside an attic window.\n"
    "6. A wooden signpost with two pointing boards and a small lantern hanging from it, standing in a tuft of grass, "
    "about 28 wide and 48 tall.\n\n"
    "No people and no animals. " + NO_WRITING + NO_FX,
    extra="With this prompt also attach `B20_tower_parts.png` from your expansion pack: these stand beside its "
          "entrance.")

ROUNDS = [
    (1, "The chest stage", "A", [1], "Needed first: the chest fix in Phase 1"),
    (2, "Bar and widget icons", "C", [2], "Phase 1, the bar and the edges"),
    (3, "Pip and the arrival sprout", "B", [3], "Phase 1, every arrival"),
    (4, "The compost heap and the Season ornament", "C", [4], "Phase 1, the Replant Seedling and ceremony"),
    (5, "Feature card pictures", "D", [5], "Phase 1, big arrivals (the icon stands in until then)"),
    (6, "The entrance props", "A", [6], "Can ship after the rest"),
]
EXTRA_ROUNDS = {1, 2, 3, 4, 5, 6}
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
    ("A spotlight, beam or glow is painted on the stage",
     "Same pieces with the spotlight, beams and glow removed. Plain, evenly lit velvet and wood."),
    ("A curtain, floor, valance or garland piece would show a seam when repeated",
     "Redo that piece so its left edge continues exactly from its right edge, so copies side by side join without a seam."),
    ("An icon is only drawn once, or the small one is just shrunk",
     "Redo with every icon drawn twice: once at 32 by 32 and once at 24 by 24, the small one redrawn simpler, not shrunk."),
    ("Pip looks different from the Pip picture",
     "Redo row 1 with Pip exactly as in the attached Pip picture: same body, planter, sprout, eyes, cheeks and size."),
    ("The compost looks dirty, rotten or steaming",
     "Same heap, but clean and cosy: dry leaves, grass and rich dark soil, with no steam, smoke, flies or anything rotten."),
    ("A fan-shaped leaf appears",
     "Same image, but every leaf round or a simple two-leaf sprout. No fan-shaped leaf anywhere."),
    ("Something is held up to a face",
     "Same image, but keep every item at chest height or lower, away from the face."),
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
    w("# Production Asset Batch 5B: the arrivals kit")
    w("")
    w("Part of the [Style Bible](STYLE_BIBLE.md). Batch revision: **1**. Style suffix version: **v1**. Written by "
      "`tools/build_asset_batch_05b.py`, which copies the suffix word for word from section 21 of the bible. Never "
      "edit this file by hand.")
    w("")
    w(f"**{len(P)} images in {len(ROUNDS)} rounds.** The art for design 0.6's arrivals (ARRIVALS.md, section 12.3): how "
      "each new feature is shown to the player, one at a time. The Phase 1 build needs it before Batch 6, so it comes "
      "as Batch 5B, and Batches 6 to 14 keep their numbers. In the order the build needs it: the chest stage, the bar "
      "and widget icons, Pip with the seed packet and the arrival sprout, the compost heap with the Season title "
      "ornament, the feature card pictures, and the entrance props.")
    w("")
    w("Sizes are in style bible v2.0, section 3. The sprout arrow, spotlight ring, ribbons, badges and panels are "
      "built by hand (section 16), the fireflies are hand-made particles, and dusk and dawn are drawn by the game "
      "(section 14), so none of them has a prompt.")
    w("")
    w("## How to do it on your phone")
    w("")
    w("The easiest way is the **master file**, as in Batches 4 and 5. Attach `Sprout_Tower_Batch5B_Master.md` and the "
      "pictures in `Sprout_Tower_Batch5B_References.zip` to one new ChatGPT chat and type **next** between images. "
      "Both files are in the project files, `art/batch05b/master/`. If the chat gets full, start a new one with the "
      "same files and type **start at image N**.")
    w("")
    w("1. Each round is **one new ChatGPT chat**.")
    w("2. At the start of a round, **attach that round's two reference images** (listed below) and paste the round's "
      "prompt in the same message, with the extra picture named in bold at its top.")
    w("3. Each prompt is one grey box. Copy the whole box, change nothing.")
    w("4. Upload the zip as well as the picture. If ChatGPT makes no zip, the picture alone is fine.")
    w("5. Save each picture as **PNG, original size**. No screenshots, no JPG, no cropping or resizing.")
    w("6. Upload the results in number order, or tell me which number each one is.")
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
    w("`B15_chest_opening_moment.png` is from your first reference pack and `B20_tower_parts.png` from your expansion "
      "pack. The `b01_` and `b02_` pictures are your own from Batches 1 and 2. `ref_card_pictures.png` is made from "
      "three cleaned card pictures. A copy of every picture is in the reference zip.")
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
            hdr += " **This prompt needs one more picture as well,** named in bold at its top."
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
    w("2. Accepted images go through the clean-up route and become game-size sprites. The stage is put together in a "
      "mock-up at a phone, a 1080p and a 1440p view; the entrance props are placed by hand beside the tower door.")
    w("3. No image in this batch shows hemp, so none needs the hemp review.")
    w("")
    assert not any('HEMP' in p['prompt'] for p in P)
    open(OUT, "w", encoding="utf-8").write("\n".join(L))
    print("prompts", len(P), "chars", sum(len(p['prompt']) for p in P))
    for p in P:
        print(p['n'], len(p['prompt']), p['fname'], p['att'])
