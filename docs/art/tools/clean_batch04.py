"""Automatic clean-up pass for Asset Batch 4. Part 1 (Loomington, World 2): images 1 to 8 (two workers per room),
9 to 11 (the eight managers), 12 (Baron Fauxliage) and 13 (Mayor Thyme crowning a Head). Part 2: 14 (weekend event
emblems), 15 (fair stall dressing) and 16 to 19 (card frames, badges, the Godly crown and reveal bursts for the five
new rarities, Mythic, Godly, Ungodly, Holy and Grailed). An image runs when its folder is in UPLOAD_DIR.

Usage: python3 -I clean_batch04.py UPLOAD_DIR OUT_DIR [ART_DIR]

UPLOAD_DIR holds one folder per image, named after its sheet without .png (b04_01_workers_w2_floor01_rooftop/),
with that image's unpacked package: the sheet, sprites/ with one PNG per pose at true size (one image pixel per
art pixel, alpha only 0 or 255) and a slices.json ({"slices": [{"name", "file", "character", "pose", "row",
"column", "native_box", "native_pivot"}]}).
OUT_DIR receives the sprite folders (same layout as the repo's art/) and review/batch04/.
ART_DIR is the repo's art/ folder (default: three folders up from this script). The room layouts of Batch 3 are
read from it, so their workers can be pointed at the new flip-books.

What came back and what this pass does about it:
- Every pose came as a tight crop with a pivot. The pivot is the centre of the pose's grid cell on the floor line
  of its row, the same point for every pose in a column, so it is the anchor: the pivot goes to the middle of the
  frame on the feet line (workers 80x80 with the feet on row 76, managers 96x96 on row 92, the Mayor's crowning
  96x128 on row 124). Cheering hops keep their hop. The feet centre is not used: in a work pose a watering can or
  a kite pulls it off the body.
- Workers came back 60 to 68 tall (World 1: about 70). Nothing is scaled: they stay as drawn, inside the 61 to 76
  of the style bible (the shortest is the round grandmother of the rooftop, short by design).
- Two big moments did not fit their frame and are fixed here, before the colour pass, so a re-run gives the same
  result: Bjorn Barrow lifts four blocks and stands 100 tall, so one block is taken out of the stack
  (stack_of_three); Madame Loom's golden thread loop is 104 wide, so its two far ends are drawn tighter
  (tighter_loop) and she stands 5 pixels left of the frame middle in that one pose.
- The workers' flip-books replace the single standing poses that Batch 3 cut from the room pictures. rooms()
  points each room's two worker parts at the new frames (idle frame, feet on the floor line, same centre as
  before). The old single-pose folders (art/actors/w2_floorNN_<room>/) are then removed from the repo by hand.
- Colour pass as in Batch 3: fold near-equal export colours (unify), snap to the master palette inside each
  person's ramps with the colour rules of Batches 2 and 3, hold the budget (24 for the person alone over the
  idle, blink, cheer and walk frames, 32 for every frame with its prop; managers and the Mayor 32), rebuild the
  ink outline. New rules for this batch, each written where it is defined: OLIVE_CLOTH, DARK_OLIVE, SKY_SHIRT,
  GREY_TEAL, PINK_DRESS, and the Mayor's COAT reaching to hue 295.
- Olive Ledger's mint (manager pose 4) came back as one flat fan-shaped leaf. It is redrawn by hand after this pass
  as a bunch of mint (edit_olive_mint.py).

Image 12 and Part 2 came back as a second kind of package: slices.json lists {"name", "file"} with an "anchor" in
frame pixels (Baron: the feet centre on the bottom row) or a "spriteWidth" and "spriteHeight" (everything else).
Every piece came at its asked size, one image pixel per art pixel:
- Baron Fauxliage: nine 96x96 frames, feet on 92, anchor on the frame middle (art/story/baron_fauxliage/).
- Event emblems and the five badges came 44x44, as asked ("fits inside 44"); each sits in a 48x48 icon at 2,2 like
  the Batch 2 icons (art/icons/events/, art/icons/rarity/). The crown is 24x14 (art/story/godly_crown/).
- Fair stall dressing at its asked sizes (art/props/fair_stall/), card frames 180x240 (art/cards/frames/) with their
  picture windows measured, bursts 64x64 (art/effects/reveal/, a bigger cell than the 48 of Common to Exotic).
- frames.json, rarity.json and bursts.json now list all eleven rarities in order; nothing is left to come.
"""
import sys
import os
import json
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cleanlib import (load, snap_many, merge_plan, apply_plan, outline, save, used, sheet, P_NAMES,  # noqa: E402
                      P_LAB)
from oklab import rgb_to_oklab  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
ART = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..',
                                                           'art')
REVIEW = os.path.join(OUT, 'review', 'batch04')
REPORT = []
MANIFESTS = {}
INKSET = {'ink'}
W_FRAME, W_FEET = 80, 76          # workers, as in Batches 1 and 2
M_FRAME, M_FEET = 96, 92          # managers, as in Batch 2 round 8
MAYOR_FRAME, MAYOR_FEET = (96, 128), 124
FLOOR_Y = 112                     # the floor line of a 360x120 room (bible section 4)


def pkg(key):
    return os.path.join(SRC, key)


def slices_of(key):
    return json.load(open(os.path.join(pkg(key), 'slices.json')))['slices']


def manifest(rel):
    if rel not in MANIFESTS:
        path = os.path.join(OUT, rel)
        MANIFESTS[rel] = json.load(open(path)) if os.path.exists(path) else {}
    return MANIFESTS[rel]


def note(cls, name, idxs, st, fixed, budget, **extra):
    cols = used(idxs)
    h, w = idxs[0].shape
    REPORT.append(dict(cls=cls, name=name, size=[w, h], files=len(idxs), source_colours=st['src'],
                       colours=len(cols), budget=budget, within_budget=len(cols) <= budget,
                       outline_pixels_fixed=fixed, mean_move=round(st['mean'], 3),
                       max_move=round(st['max'], 3), palette=cols, **extra))


def unify(raw, tol=0.015):
    """Fold source colours that are nearly the same (OKLab distance under tol) into the most used of them
    (as in clean_batch03.py)."""
    op = raw[..., 3] == 255
    if not op.any():
        return raw
    cols, inv, cnt = np.unique(raw[op][:, :3], axis=0, return_inverse=True, return_counts=True)
    lab = rgb_to_oklab(cols.astype(np.float64))
    to = np.arange(len(cols))
    for i in np.argsort(-cnt):
        if to[i] != i:
            continue
        near = (np.sqrt(((lab - lab[i]) ** 2).sum(-1)) < tol) & (to == np.arange(len(cols)))
        near[i] = False
        to[near] = i
    out = raw.copy()
    px = out[op]
    px[:, :3] = cols[to[inv.ravel()]]
    out[op] = px
    return out


def place(img, pivot, frame, feet, cx, name):
    """Put a tight crop into its frame: pivot on (cx, feet). Returns the frame and the x shift used to keep the
    pose inside the frame (0 when it fit)."""
    fw, fh = frame
    h, w = img.shape[:2]
    x0, y0 = cx - pivot[0], feet - pivot[1]
    assert w <= fw and 0 <= y0 and y0 + h <= fh, '%s does not fit its frame (%dx%d at y %d)' % (name, w, h, y0)
    xs = min(max(x0, 0), fw - w)
    out = np.zeros((fh, fw, 4), np.uint8)
    out[y0:y0 + h, xs:xs + w] = img
    return out, xs - x0


# ---------------------------------------------------------------- fixes for two big moments
def stack_of_three(img):
    """Bjorn Barrow, pose 4: the top block of four sits on rows 0 to 9 of the crop, the second on rows 9 to 18 with
    a seam of two dark rows between them. Rows 9 to 18 go, so the top block sits on the full dark seam (row 19)
    above the third: three blocks, 90 tall instead of 100."""
    assert img.shape[0] == 100, img.shape
    return np.concatenate([img[:9], img[19:]], 0)


def squash_cols(img, x0, x1, n):
    """Columns x0..x1-1 become n columns. Each new column takes every opaque pixel of the old columns that fall on
    it (the later column wins where two overlap), so a thin line stays joined: it only gets steeper."""
    src = img[:, x0:x1]
    out = np.zeros((img.shape[0], n, 4), np.uint8)
    for i in range(x1 - x0):
        j = i * n // (x1 - x0)
        m = src[:, i, 3] > 0
        out[m, j] = src[m, i]
    return np.concatenate([img[:, :x0], out, img[:, x1:]], 1)


def tighter_loop(img):
    """Madame Loom, pose 4: the loop of golden thread reaches 48 pixels left and 56 right of her feet; a manager
    frame has 48 a side. Columns 0 to 13 on the left hold nothing but the thread, and so do columns 99 to 103 on the
    right (the cane head ends at 98). The left 14 become 9 and the right 5 become 2, so the loop turns a little
    tighter at both ends and the pose is 96 wide."""
    assert img.shape[1] == 104, img.shape
    img = squash_cols(img, 99, 104, 2)
    return squash_cols(img, 0, 14, 9)


FIXES = {'bjorn_barrow_04_heave_ho': (stack_of_three, lambda p: (p[0], p[1] - 10)),
         'madame_loom_04_golden_thread': (tighter_loop, lambda p: (p[0] - 5, p[1]))}


def crop_of(key, s):
    img = load(os.path.join(pkg(key), s['file']))
    nb = s['native_box']
    assert img.shape[:2] == (nb['height'], nb['width']), s['name']
    piv = (s['native_pivot']['x'], s['native_pivot']['y'])
    if s['name'] in FIXES:
        fix, move = FIXES[s['name']]
        img, piv = fix(img), move(piv)
    return img, piv


# ---------------------------------------------------------------- colour rules (from Batches 2 and 3)
# a deep brown skin sits between the skin ramp and the dark golds; it must not turn khaki
BROWN_SKIN = (lambda L, C, h: h < 56 and C > 0.08 and 0.28 < L < 0.72, {'skin'})
# the brickyard mixer's orange work vest is as red-orange as his skin, only stronger: skin stops at chroma 0.14
BROWN_SKIN_SOFT = (lambda L, C, h: h < 56 and 0.08 < C < 0.14 and 0.28 < L < 0.72, {'skin'})
# tin and glass are greys with almost no colour: they belong on steel
TIN = (lambda L, C, h: C < 0.04 and 100 <= h < 260 and L > 0.28, {'steel'})
# olive cloth went teal on sage without this
OLIVE = (lambda L, C, h: 90 <= h < 135 and C > 0.035 and L < 0.6, {'leaf-1', 'leaf-2', 'leaf-3'})
# ChatGPT's strong mustard yellow sits nearer the pale wood-6 than gold-3
YELLOW = (lambda L, C, h: 68 <= h < 90 and C > 0.14, {'gold'})
# dusty plum and lavender cloth (hue about 350): nearest colour put it on pink rose-2 or on grey ash
PLUMCLOTH = (lambda L, C, h: h >= 330 and 0.09 <= C < 0.13 and 0.42 < L < 0.72,
             {'lavender-3', 'lavender-4', 'lavender-5'})
DUSTYPLUM = (lambda L, C, h: h >= 330 and 0.06 < C < 0.09 and 0.42 < L < 0.72,
             {'lavender-4', 'lavender-5', 'stone-3', 'stone-4'})
# a sage-green dress that came back khaki
SAGE_DRESS = (lambda L, C, h: 75 <= h < 135 and 0.04 < C < 0.12 and 0.4 < L < 0.8,
              {'sage-2', 'sage-3', 'sage-4', 'sage-5'})
# Mayor Thyme, as in Batch 3: light tan skin snaps to skin and then moves one step darker; periwinkle coat; red sash
MAYOR_SKIN = (lambda L, C, h: 35 <= h < 68 and 0.06 < C < 0.17 and 0.45 < L < 0.9, {'skin'})
# Batch 4: his coat came back more lavender (hue 288), so the coat rule reaches to 295 to keep the Batch 3 blue
COAT = (lambda L, C, h: 255 <= h < 295 and C > 0.06 and L > 0.36, {'sky-2', 'sky-3', 'sky-4'})
RIBBON = (lambda L, C, h: (h < 32 or h >= 350) and C > 0.15, {'red'})
# Batch 4: olive cloth (hue 98 to 106) counts as warm, so it went mustard-gold: the kiosk worker's green beret and
# striped apron. Olive is green in the briefs, and the palette's greens are the leaf ramp
OLIVE_CLOTH = (lambda L, C, h: 92 <= h < 135 and C > 0.04 and L < 0.7, {'leaf-1', 'leaf-2', 'leaf-3', 'leaf-4'})
# Batch 4: the kiosk waiter's dark green waistcoat came back an almost grey dark olive (hue 81 to 91) and went to
# stone and brown
DARK_OLIVE = (lambda L, C, h: 75 <= h < 100 and C < 0.05 and L < 0.45, {'leaf-1', 'leaf-2', 'sage-1'})
# Batch 4: the weaver's sky-blue shirt sat between sky and steel and came out speckled
SKY_SHIRT = (lambda L, C, h: 245 <= h < 270 and C > 0.04 and L > 0.45, {'sky-3', 'sky-4', 'sky-5'})
# Batch 4: grey-teal cloth (the papermaker's rubber apron, Kit Foldaway's neckerchief, hue 180 to 210) went blue.
# Not together with TIN, which claims the same greys for steel
GREY_TEAL = (lambda L, C, h: 160 <= h < 215 and C > 0.015 and 0.3 < L < 0.62, {'sage-2', 'teal-1', 'teal-2'})
# Batch 4: the bistro cook's dusty pink dress (#c0635e, hue 24) went orange on clay
PINK_DRESS = (lambda L, C, h: 15 <= h < 32 and 0.075 < C < 0.13 and 0.48 < L < 0.7,
              {'blush', 'rose-1', 'rose-2', 'clay-2'})

PEOPLE = {'skin', 'blush', 'ash', 'white', 'cream', 'gold', 'wood', 'clay', 'stone', 'steel'}

# ---------------------------------------------------------------- images 1 to 8: workers, two per room
# sheet: (floor, room folder of Batch 3 or None, [(folder, who, extra ramps, accents kept, rules, Batch 3 part)] A, B)
WORKERS = {
    'b04_01_workers_w2_floor01_rooftop': (1, 'w2_floor01_rooftop_garden', [
        ('w2_floor01_worker1', 'Rooftop Garden Beds, lead: the young man with the watering can',
         {'sky', 'leaf', 'sage'}, {'sky'}, [TIN, YELLOW, OLIVE], 'watering_worker'),
        ('w2_floor01_worker2', 'Rooftop Garden Beds, second: the grandmother in the mustard cardigan',
         {'teal', 'leaf', 'sage'}, {'teal'}, [BROWN_SKIN, YELLOW], 'seedling_tray_worker')]),
    'b04_02_workers_w2_floor02_kiosk': (2, 'w2_floor02_herb_kiosk', [
        ('w2_floor02_worker1', 'Corner Herb Kiosk, lead: the young woman in the green beret',
         {'leaf', 'sage', 'red'}, {'red', 'leaf'}, [OLIVE_CLOTH], 'mint_bundling_worker'),
        ('w2_floor02_worker2', 'Corner Herb Kiosk, second: the young man in the green waistcoat and bow tie',
         {'leaf', 'sage', 'teal'}, {'leaf'}, [BROWN_SKIN, DARK_OLIVE, OLIVE_CLOTH], 'mint_serving_worker')]),
    'b04_03_workers_w2_floor03_mill': (3, 'w2_floor03_weaving_mill', [
        ('w2_floor03_worker1', 'Canvas Weaving Mill, lead: the young woman at the loom in the red headscarf',
         {'red', 'rose-1'}, {'red'}, None, 'weaving_worker'),
        ('w2_floor03_worker2', 'Canvas Weaving Mill, second: the bald weaver carrying a bolt of canvas',
         {'sky'}, {'sky'}, [BROWN_SKIN, SKY_SHIRT], 'canvas_carrying_worker')]),
    'b04_04_workers_w2_floor04_paper': (4, 'w2_floor04_paper_workshop', [
        ('w2_floor04_worker1', 'Paper Workshop, lead: the young papermaker in glasses',
         {'teal', 'sage'}, {'teal', 'sage'}, [YELLOW, GREY_TEAL], 'papermaking_worker'),
        ('w2_floor04_worker2', 'Paper Workshop, second: the young woman with the kite',
         {'lavender', 'red'}, {'red', 'lavender'}, [PLUMCLOTH, DUSTYPLUM, YELLOW], 'kite_worker')]),
    'b04_05_workers_w2_floor05_bistro': (5, None, [
        ('w2_floor05_worker1', 'Spice Kitchen Bistro, lead: the young cook in the white cap (new)',
         {'red', 'leaf'}, {'red', 'leaf'}, None, None),
        ('w2_floor05_worker2', 'Spice Kitchen Bistro, second: the cook in the yellow headscarf (from v2 floor 08)',
         {'leaf', 'sage', 'rose'}, {'leaf', 'rose'}, [YELLOW, OLIVE, PINK_DRESS], None)]),
    'b04_06_workers_w2_floor06_atelier': (6, 'w2_floor06_atelier', [
        ('w2_floor06_worker1', "Tailor's Atelier, lead: the older tailor in the lavender waistcoat",
         {'lavender'}, {'lavender'}, [BROWN_SKIN, YELLOW, PLUMCLOTH, DUSTYPLUM], 'sewing_worker_machine'),
        ('w2_floor06_worker2', "Tailor's Atelier, second: the young seamstress in the sage dress",
         {'sage', 'leaf', 'red'}, {'red', 'sage'}, [SAGE_DRESS], 'shirt_worker')]),
    'b04_07_workers_w2_floor07_brickyard': (7, 'w2_floor07_brickyard', [
        ('w2_floor07_worker1', 'Hempcrete Brickyard, lead: the mixer in the orange vest',
         set(), set(), [BROWN_SKIN_SOFT], 'mixing_worker'),
        ('w2_floor07_worker2', 'Hempcrete Brickyard, second: the builder in the red cap',
         {'red', 'sky'}, {'red', 'sky'}, [TIN], 'bricklaying_worker')]),
    'b04_08_workers_w2_floor08_emporium': (8, 'w2_floor08_emporium', [
        ('w2_floor08_worker1', 'Grand Emporium, lead: the gift wrapper with the lavender scarf',
         {'lavender', 'sky', 'leaf', 'rose'}, {'lavender', 'leaf'}, [PLUMCLOTH, DUSTYPLUM], 'parcel_wrapping_worker'),
        ('w2_floor08_worker2', 'Grand Emporium, second: the porter in the red cap',
         {'red', 'rose', 'lavender', 'sky', 'leaf'}, {'red'}, None, 'gift_box_porter')]),
}


def pose_name(s):
    return s['pose'].strip().lower().replace(' ', '_').replace('-', '_')


def workers():
    for key, (floor, _, people) in WORKERS.items():
        if not os.path.isdir(pkg(key)):
            continue
        by = {}
        for s in slices_of(key):
            by.setdefault(s['character'], []).append(s)
        assert sorted(by) == ['A', 'B'], key
        pairs = []
        for ch, (folder, who, extra, keep, rules, _) in zip(['A', 'B'], people):
            sps = sorted(by[ch], key=lambda s: (s['row'], s['column']))
            assert len(sps) == 9, (key, ch)
            raws, shifts = [], []
            for s in sps:
                img, piv = crop_of(key, s)
                fr, dx = place(img, piv, (W_FRAME, W_FRAME), W_FEET, W_FRAME // 2, s['name'])
                raws.append(unify(fr))
                shifts.append(dx)
            ramps = PEOPLE | extra
            idxs, st = snap_many(raws, ramps | INKSET, rules=rules)
            # the person alone: idle, blink, cheer and the three walk frames
            idxs = apply_plan(idxs, merge_plan(idxs[:6], 24, {'blush'} | keep))
            person = used(idxs[:6])
            idxs = apply_plan(idxs, merge_plan(idxs, 32, set(person) | keep))
            fixed = 0
            for i in range(9):
                idxs[i], n = outline(idxs[i], keep_thin=True)
                fixed += n
            mf = manifest('actors/%s/frames.json' % folder)
            mf.clear()
            mf.update(who=who, world=2, floor=floor, frame=[W_FRAME, W_FRAME], baseline_y=W_FEET,
                      source=key + '.png', frames=[],
                      note='Flip-book frames: idle, blink, cheer, three walk frames, three work frames. The face is '
                           'replaced later by one hand-drawn head per person.')
            for i, (s, idx) in enumerate(zip(sps, idxs)):
                fname = '%02d_%s_%dx%d.png' % (i + 1, pose_name(s), W_FRAME, W_FRAME)
                save(idx, os.path.join(OUT, 'actors', folder, fname))
                mf['frames'].append(dict(name=pose_name(s), file=fname))
            note('actor', '%s (9 frames)' % folder, idxs, st, fixed, 32, person_colours=len(person),
                 kept_inside=[d for d in shifts if d])
            pairs += list(zip(raws, idxs))
        sheet(pairs, 9, 3, os.path.join(REVIEW, '%s_before_after.png' % key[:6]))


def rooms():
    """Point each Batch 3 room's two worker parts at the new flip-books: the idle frame, feet on the floor line,
    centred where the single standing pose stood."""
    for key, (floor, room, people) in WORKERS.items():
        if room is None or not os.path.isdir(pkg(key)):
            continue
        rel = 'props/%s/floor.json' % room
        f = manifest(rel)
        if not f:
            f.update(json.load(open(os.path.join(ART, rel))))
        parts = {}
        for name, p in f['parts'].items():
            hit = [pp for pp in people if pp[5] == name]
            if p['cls'] == 'actor' and hit:
                folder = hit[0][0]
                frames = json.load(open(os.path.join(OUT, 'actors', folder, 'frames.json')))
                cx = p['origin_on_floor'][0] + p['size'][0] // 2
                name = folder.split('_')[-1]
                p = dict(file='../../actors/%s/%s' % (folder, frames['frames'][0]['file']), size=[W_FRAME, W_FRAME],
                         origin_on_floor=[cx - W_FRAME // 2, FLOOR_Y - W_FEET], cls='actor',
                         frames='../../actors/%s/frames.json' % folder)
            parts[name] = p
        assert sum(p['cls'] == 'actor' for p in parts.values()) == 2, rel
        assert all(p['file'].startswith('../../actors/w2_floor%02d_worker' % floor)
                   for p in parts.values() if p['cls'] == 'actor'), rel
        f['parts'] = parts
        f['note'] = ("Loomington. Drawn on a finer pixel than the game grid, so every item was brought to five sixths in "
                     "the clean-up. The two workers are the Batch 4 flip-books (worker1 and worker2, 80x80, feet on "
                     "the floor line); the layout shows their idle frame. Workers are drawn after the props.")


# ---------------------------------------------------------------- images 9 to 11: managers
# character: (floor, design id, rarity, extra ramps, accents kept, rules)
MANAGERS = {
    'Bram Applewhite': (1, 'card.manager.bram_applewhite', 'common', {'red', 'leaf'}, {'leaf'}, [YELLOW]),
    'Olive Ledger': (2, 'card.manager.olive_ledger', 'common', {'leaf', 'sage', 'lavender'}, {'leaf', 'lavender'},
                     [OLIVE]),
    'Tansy Treadle': (3, 'card.manager.tansy_treadle', 'uncommon', {'sky', 'red'}, {'red', 'sky'}, None),
    'Kit Foldaway': (4, 'card.manager.kit_foldaway', 'uncommon', {'teal', 'sky', 'sage'}, {'teal', 'sky'},
                     [BROWN_SKIN, YELLOW, GREY_TEAL]),
    'Barley Biggs': (5, 'card.manager.barley_biggs', 'rare', {'leaf', 'red'}, {'leaf', 'red'}, [YELLOW]),
    'Hazel Thimble': (6, 'card.manager.hazel_thimble', 'epic', {'red'}, {'red'}, None),
    'Bjorn Barrow': (7, 'card.manager.bjorn_barrow', 'legendary', {'red', 'leaf'}, {'red'}, [YELLOW, TIN]),
    'Madame Loom': (8, 'card.manager.madame_loom', 'exotic', {'lavender', 'rose', 'sky', 'red'},
                    {'sky', 'rose', 'lavender'}, [PLUMCLOTH]),
}
MGR_POSES = ['stand', 'work', 'cheer', 'big_moment']   # the World 1 names, so the game treats every manager alike
MGR_SHEETS = ['b04_09_managers_w2_floors01_03', 'b04_10_managers_w2_floors04_06', 'b04_11_managers_w2_floors07_08']


def managers():
    for key in MGR_SHEETS:
        if not os.path.isdir(pkg(key)):
            continue
        by = {}
        for s in slices_of(key):
            by.setdefault(s['character'], []).append(s)
        pairs = []
        for ch, sps in by.items():
            floor, mid, rarity, extra, keep, rules = MANAGERS[ch]
            sps = sorted(sps, key=lambda s: s['column'])
            assert len(sps) == 4, (key, ch)
            raws, shifts = [], []
            for s in sps:
                img, piv = crop_of(key, s)
                fr, dx = place(img, piv, (M_FRAME, M_FRAME), M_FEET, M_FRAME // 2, s['name'])
                raws.append(unify(fr))
                shifts.append(dx)
            idxs, st = snap_many(raws, PEOPLE | extra | INKSET, rules=rules)
            idxs = apply_plan(idxs, merge_plan(idxs, 32, {'blush'} | keep))
            fixed = 0
            for i in range(4):
                idxs[i], n = outline(idxs[i], keep_thin=True)
                fixed += n
            folder = 'w2_floor%02d_manager' % floor
            mf = manifest('actors/%s/frames.json' % folder)
            mf.clear()
            mf.update(who=ch, id=mid, rarity=rarity, world=2, floor=floor, frame=[M_FRAME, M_FRAME],
                      baseline_y=M_FEET, source=key + '.png', frames=[],
                      note='Manager frames: stand, work, cheer, big moment. Stand at the manager spot at the right '
                           'end of the floor. The face is replaced later by one hand-drawn head; the stand frame '
                           'is also the card picture.')
            for i, (name, s, idx) in enumerate(zip(MGR_POSES, sps, idxs)):
                fname = '%02d_%s_%dx%d.png' % (i + 1, name, M_FRAME, M_FRAME)
                save(idx, os.path.join(OUT, 'actors', folder, fname))
                mf['frames'].append(dict(name=name, file=fname, pose=s['pose']))
            if ch == 'Bjorn Barrow':
                mf['note'] += ' Big moment: three blocks over his head (the sheet had four, too tall for the frame).'
            if ch == 'Madame Loom':
                mf['note'] += (' Big moment: her golden thread loop fills the frame edge to edge, and she stands 5 '
                               'pixels left of the middle in that pose.')
            note('actor', '%s, %s (4 frames)' % (folder, ch), idxs, st, fixed, 32, kept_inside=[d for d in shifts if d])
            pairs += list(zip(raws, idxs))
        sheet(pairs, 4, 3, os.path.join(REVIEW, '%s_before_after.png' % key[:6]))


# ---------------------------------------------------------------- image 13: Mayor Thyme crowns a Head
def mayor_crowning():
    key = 'b04_13_mayor_thyme_crowning'
    if not os.path.isdir(pkg(key)):
        return
    sps = sorted(slices_of(key), key=lambda s: s['column'])
    raws, names = [], []
    for s in sps:
        img, piv = crop_of(key, s)
        fr, dx = place(img, piv, MAYOR_FRAME, MAYOR_FEET, MAYOR_FRAME[0] // 2, s['name'])
        assert dx == 0, s['name']
        raws.append(unify(fr))
        names.append(pose_name(s))
    ramps = PEOPLE | {'sky', 'leaf', 'sage', 'red', 'rose', 'lavender'} | INKSET
    idxs, st = snap_many(raws, ramps, rules=[MAYOR_SKIN, COAT, RIBBON, YELLOW, OLIVE])
    # one step darker on the skin ramp, as for his first four poses in Batch 3
    darker = {P_NAMES.index('skin-%d' % k): P_NAMES.index('skin-%d' % (k - 1)) for k in range(2, 7)}
    fixed = 0
    for i in range(len(idxs)):
        o = idxs[i].copy()
        for a, b in darker.items():
            o[idxs[i] == a] = b
        idxs[i], n = outline(o, keep_thin=True)
        fixed += n
    idxs = apply_plan(idxs, merge_plan(idxs, 32, {'skin', 'red'}))
    rel = 'story/mayor_thyme/mayor_thyme.json'
    mf = manifest(rel)
    if not mf:
        mf.update(json.load(open(os.path.join(ART, rel))))
    crown = dict(frame=list(MAYOR_FRAME), baseline_y=MAYOR_FEET, source=key + '.png', frames=[],
                 note='The crowning at the Harvest Festival, when a world earns its tenth Mastery star and its Head '
                      'becomes Godly. A taller frame than his first four poses (96x128, feet on y 124) because he '
                      'raises the crown over his head. Skin moved one step darker, as in Batch 3.')
    for i, (name, idx) in enumerate(zip(names, idxs)):
        fname = '%02d_%s_%dx%d.png' % (i + 5, name, *MAYOR_FRAME)
        save(idx, os.path.join(OUT, 'story', 'mayor_thyme', fname))
        crown['frames'].append(dict(name=name, file=fname))
    mf['crowning'] = crown
    note('story', 'mayor_thyme crowning (4 frames)', idxs, st, fixed, 32)
    sheet(list(zip(raws, idxs)), 4, 3, os.path.join(REVIEW, 'b04_13_mayor_crowning_before_after.png'))


# ---------------------------------------------------------------- image 12 and Part 2: the second kind of package
def items_of(key):
    """{name: rgba} for a package whose slices give spriteWidth and spriteHeight."""
    out = {}
    for s in slices_of(key):
        img = load(os.path.join(pkg(key), s['file']))
        assert img.shape[:2] == (s['spriteHeight'], s['spriteWidth']), s['name']
        out[s['name']] = unify(img)
    return out


def clean_set(cls, name, raws, ramps, budget, edge=True, thin=False, rules=None, keep=()):
    """One shared colour map and budget for a set of images (the frames of one burst, or one icon)."""
    idxs, st = snap_many(raws, set(ramps) | INKSET, rules=rules)
    fixed = 0
    if edge:
        for i in range(len(idxs)):
            idxs[i], n = outline(idxs[i], keep_thin=thin)
            fixed += n
    idxs = apply_plan(idxs, merge_plan(idxs, budget, keep))
    note(cls, name, idxs, st, fixed, budget)
    return idxs


def in_icon(img, size=48, at=2):
    """An RGBA picture or an index image placed on an empty icon canvas, at the bible's 2-pixel margin."""
    out = np.full((size, size) + img.shape[2:], -1 if img.ndim == 2 else 0, img.dtype)
    h, w = img.shape[:2]
    out[at:at + h, at:at + w] = img
    return out


def drop_lone_ink(idx, max_px=4):
    """As in clean_batch02.py: small specks drawn only in dark outline colour read as dirt, so they go."""
    a = idx >= 0
    h, w = a.shape
    dark = a & (P_LAB[:, 0][np.where(a, idx, 0)] < 0.36)
    lab = np.zeros((h, w), np.int32)
    out, removed, n = idx.copy(), 0, 0
    for y0, x0 in zip(*np.nonzero(a)):
        if lab[y0, x0]:
            continue
        n += 1
        stack, comp = [(y0, x0)], []
        lab[y0, x0] = n
        while stack:
            y, x = stack.pop()
            comp.append((y, x))
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < h and 0 <= xx < w and a[yy, xx] and not lab[yy, xx]:
                        lab[yy, xx] = n
                        stack.append((yy, xx))
        if len(comp) <= max_px and all(dark[p] for p in comp):
            for p in comp:
                out[p] = -1
            removed += len(comp)
    return out, removed


def window_of(alpha):
    """The biggest run of transparent pixels that a card frame encloses (clean_batch02.py took them all)."""
    outside = np.zeros_like(alpha)
    outside[0, :] = ~alpha[0, :]
    outside[-1, :] = ~alpha[-1, :]
    outside[:, 0] |= ~alpha[:, 0]
    outside[:, -1] |= ~alpha[:, -1]
    h, w = alpha.shape
    while True:
        p = np.pad(outside, 1)
        grow = (p[0:h, 1:w + 1] | p[2:h + 2, 1:w + 1] | p[1:h + 1, 0:w] | p[1:h + 1, 2:w + 2]) & ~alpha
        grow |= outside
        if (grow == outside).all():
            break
        outside = grow
    # the window is the biggest enclosed hole; small pockets between pearls, rays or braid strands are not
    holes = ~alpha & ~outside
    lab, best, best_n, n = np.zeros((h, w), np.int32), 0, 0, 0
    for y0, x0 in zip(*np.nonzero(holes)):
        if lab[y0, x0]:
            continue
        n += 1
        stack, size = [(y0, x0)], 0
        lab[y0, x0] = n
        while stack:
            y, x = stack.pop()
            size += 1
            for yy, xx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if 0 <= yy < h and 0 <= xx < w and holes[yy, xx] and not lab[yy, xx]:
                    lab[yy, xx] = n
                    stack.append((yy, xx))
        if size > best_n:
            best, best_n = n, size
    return lab == best


# image 12: Baron Fauxliage, the plastic-plant salesman. Lime and bubblegum pink check suit, lime bowler with a pink
# plastic flower, yellow bow tie, white spats, a too-green plastic plant in a pink planter.
BARON_FRAME, BARON_FEET = 96, 92


def baron():
    key = 'b04_12_baron_fauxliage'
    if not os.path.isdir(pkg(key)):
        return
    raws, names = [], []
    for s in slices_of(key):
        img = load(os.path.join(pkg(key), s['file']))
        assert img.shape[0] == s['anchor']['y'] + 1, s['name']
        fr, dx = place(img, (s['anchor']['x'], s['anchor']['y'] + 1), (BARON_FRAME, BARON_FRAME), BARON_FEET,
                       BARON_FRAME // 2, s['name'])
        assert dx == 0, s['name']
        raws.append(unify(fr))
        names.append(s['name'])
    idxs, st = snap_many(raws, PEOPLE | {'leaf', 'rose', 'lavender'} | INKSET, rules=[YELLOW])
    idxs = apply_plan(idxs, merge_plan(idxs, 32, {'blush', 'rose', 'leaf'}))
    fixed = 0
    for i in range(len(idxs)):
        idxs[i], n = outline(idxs[i], keep_thin=True)
        fixed += n
    mf = manifest('story/baron_fauxliage/baron_fauxliage.json')
    mf.clear()
    mf.update(who='Baron Fauxliage', role='story character: the plastic-plant salesman, the comic foil at the Harvest '
                                          'Festival', frame=[BARON_FRAME, BARON_FRAME], baseline_y=BARON_FEET,
              source=key + '.png', frames=[],
              note='Nine poses for his short scenes and the Festival, built like a manager. Clean-shaven, button nose, '
                   'bushy eyebrows (Batch 4 revision 3). The face is replaced later by one hand-drawn head.')
    for i, (name, idx) in enumerate(zip(names, idxs)):
        fname = '%02d_%s_%dx%d.png' % (i + 1, name, BARON_FRAME, BARON_FRAME)
        save(idx, os.path.join(OUT, 'story', 'baron_fauxliage', fname))
        mf['frames'].append(dict(name=name, file=fname))
    note('story', 'baron_fauxliage (9 frames)', idxs, st, fixed, 32)
    sheet(list(zip(raws, idxs)), 9, 3, os.path.join(REVIEW, 'b04_12_baron_before_after.png'))


# image 14: the four weekend event emblems, 44x44 inside a 48x48 icon
EVENTS = {
    'herb_fair': ({'wood', 'gold', 'leaf', 'red', 'cream', 'clay'}, {'leaf', 'red'}),
    'night_market': ({'wood', 'gold', 'red', 'cream', 'clay', 'lavender'}, {'red', 'lavender'}),   # plum pole
    'hemp_harvest_home': ({'wood', 'gold', 'cream', 'clay-5'}, set()),
    'blossom_parade': ({'cream', 'red', 'gold', 'rose', 'lavender', 'leaf', 'wood'},
                       {'rose-2', 'lavender-4', 'leaf-3', 'cream-4', 'red-2', 'gold-3'}),   # cream drum, red rim, gold cord
}


def event_emblems():
    key = 'b04_14_event_emblems'
    if not os.path.isdir(pkg(key)):
        return
    items = items_of(key)
    mf = manifest('icons/events/events.json')
    mf.clear()
    mf.update(size=[48, 48], order=list(EVENTS), emblems={}, source=key + '.png',
              note='The four weekend events, one each weekend in turn. The emblem shows on the event banner, the fair '
                   'stall and the calendar. Smaller sizes are drawn by hand from these.')
    pairs = []
    for name, (ramps, keep) in EVENTS.items():
        raw = in_icon(items[name])
        idx = clean_set('icon', 'event_' + name, [raw], ramps, 16, keep=keep)[0]
        fname = 'event_%s_48.png' % name
        save(idx, os.path.join(OUT, 'icons', 'events', fname))
        mf['emblems'][name] = fname
        pairs.append((raw, idx))
    sheet(pairs, 4, 4, os.path.join(REVIEW, 'b04_14_event_emblems_before_after.png'))


# image 15: fair stall dressing, at the sizes asked
DRESSING = {
    'herb_fair_bunting': ({'red', 'cream', 'leaf', 'gold', 'lavender', 'wood'}, {'red', 'leaf', 'lavender', 'gold'},
                          'herb_fair', 'garland'),
    'night_market_lantern_garland': ({'gold', 'rose', 'lavender', 'wood', 'clay'}, {'rose', 'lavender'},
                                     'night_market', 'garland'),
    'hemp_harvest_stalk_garland': ({'cream', 'gold', 'wood'}, set(), 'hemp_harvest_home', 'garland'),
    'blossom_parade_garland': ({'rose', 'lavender', 'leaf', 'gold', 'wood'}, {'rose', 'lavender', 'leaf'},
                               'blossom_parade', 'garland'),
    'striped_awning': ({'red', 'cream', 'wood', 'clay'}, {'red'}, None, 'awning, repeats left to right'),
    'prize_table': ({'wood', 'red', 'cream', 'leaf', 'sky', 'gold', 'clay'},
                    {'leaf-3', 'sky-3', 'red-2', 'cream-4', 'gold-3'}, None, 'prop'),   # red and cream gingham, gold cup
    'ticket_booth': ({'wood', 'red', 'cream', 'gold', 'leaf', 'clay'}, {'leaf', 'red'}, None, 'prop'),
    'pennant_pole': ({'red', 'cream', 'gold', 'leaf', 'wood'}, {'leaf', 'red'}, None, 'prop'),
}


def fair_dressing():
    key = 'b04_15_fair_stall_dressing'
    if not os.path.isdir(pkg(key)):
        return
    items = items_of(key)
    mf = manifest('props/fair_stall/fair_stall.json')
    mf.clear()
    mf.update(source=key + '.png', parts={},
              note='Dressing for the fair stall, the five-floor mini tower that reuses World 1 rooms 1 to 5 on event '
                   'weekends. One garland per event hangs across the top of each room; the awning repeats; the prize '
                   'table, ticket booth and pennant pole stand on the floor line.')
    pairs = []
    for name, (ramps, keep, event, kind) in DRESSING.items():
        raw = items[name]
        h, w = raw.shape[:2]
        idx = clean_set('prop', name, [raw], ramps, 16, thin=True, keep=keep)[0]
        fname = '%s_%dx%d.png' % (name, w, h)
        save(idx, os.path.join(OUT, 'props', 'fair_stall', fname))
        part = dict(file=fname, size=[w, h], kind=kind)
        if event:
            part['event'] = event
        mf['parts'][name] = part
        pairs.append((raw, idx))
    sheet(pairs, 4, 3, os.path.join(REVIEW, 'b04_15_fair_dressing_before_after.png'))


# images 16 to 19: the five new rarities
NEW_TIERS = ['mythic', 'godly', 'ungodly', 'holy', 'grailed']
LADDER = ['common', 'uncommon', 'rare', 'epic', 'legendary', 'mythic', 'exotic', 'godly', 'ungodly', 'holy', 'grailed']
PANEL = {'cream', 'wood', 'clay-5'}       # the name ribbon and the two panel rows, as on the six Batch 2 frames
TEN = {'red', 'clay', 'gold', 'leaf', 'teal', 'sky', 'lavender', 'rose', 'white', 'wood'}
FRAMES = {
    'mythic': ({'lavender', 'teal', 'sage', 'leaf', 'gold', 'sky-1', 'sky-2'} | PANEL, {'lavender', 'teal', 'leaf'}),
    'godly': ({'gold', 'white', 'ash', 'stone-4', 'stone-5', 'lavender-5', 'lavender-6'} | PANEL, {'white'}),
    'ungodly': ({'stone', 'red', 'rose-1', 'gold', 'clay-1', 'lavender-1'} | PANEL, {'red', 'stone'}),
    'holy': ({'white', 'ash', 'stone-4', 'stone-5', 'lavender-5', 'lavender-6', 'sky-4', 'sky-5', 'rose-4', 'gold'}
             | PANEL, {'sky', 'lavender'}),
    # liquid gold first: the ten braided colours may share shades, the gold and the panels may not
    'grailed': (TEN | {'cream', 'clay-5', 'ash'},
                {'gold', 'cream', 'red-2', 'leaf-3', 'teal-3', 'sky-3', 'lavender-4', 'rose-3'}, [YELLOW]),
}
BADGES = {
    'mythic': ({'lavender', 'teal', 'sage', 'leaf', 'gold', 'sky-1', 'sky-2', 'cream'}, {'teal', 'lavender', 'sky'}),
    'godly': ({'gold', 'cream', 'white', 'ash', 'stone-4', 'stone-5', 'lavender-5', 'lavender-6'}, {'gold'}),
    'ungodly': ({'stone-1', 'stone-2', 'red', 'rose-1', 'gold', 'clay-1'}, {'red', 'gold'}),
    'holy': ({'white', 'ash', 'stone-3', 'stone-4', 'stone-5', 'lavender-4', 'lavender-5', 'lavender-6', 'sky-5',
              'cream'}, {'lavender'}),
    'grailed': (TEN | {'cream'}, {'gold'}, [YELLOW]),   # the can is gold, never yellow-green
}
CROWN_RAMPS = {'white', 'cream', 'gold', 'ash', 'stone-4', 'stone-5', 'lavender-5', 'lavender-6'}
BURSTS = {
    'mythic': ({'teal', 'sage', 'lavender', 'gold', 'cream'}, 'aurora_petals'),
    'godly': ({'gold', 'cream', 'white', 'ash', 'stone-5', 'leaf-4'}, 'sunburst_pearls'),
    'ungodly': ({'stone', 'red', 'gold', 'rose-1', 'lavender-1'}, 'eclipse_shards'),
    'holy': ({'white', 'ash', 'stone-4', 'stone-5', 'lavender-5', 'lavender-6', 'sky', 'cream'}, 'pearls_and_clouds'),
    'grailed': (TEN | {'cream'}, 'golden_fountain'),
}
BURST_STEPS = ['start', 'expand', 'peak', 'scatter']


def from_art(rel):
    mf = manifest(rel)
    if not mf:
        mf.update(json.load(open(os.path.join(ART, rel))))
    return mf


def rarity_kit():
    have = [k for k in ('b04_16_card_frames_mythic_godly_ungodly', 'b04_17_card_frames_holy_grailed',
                        'b04_18_rarity_badges_mythic_grailed', 'b04_19_reveal_bursts_mythic_grailed')
            if os.path.isdir(pkg(k))]
    if not have:
        return
    # card frames
    frames = {}
    for k in ('b04_16_card_frames_mythic_godly_ungodly', 'b04_17_card_frames_holy_grailed'):
        if os.path.isdir(pkg(k)):
            frames.update(items_of(k))
    if frames:
        mf = from_art('cards/frames/frames.json')
        pairs = []
        for r in NEW_TIERS:
            if r not in frames:
                continue
            ramps, keep, *rules = FRAMES[r]
            idx = clean_set('card', 'card_frame_' + r, [frames[r]], ramps, 32, keep=keep,
                            rules=rules[0] if rules else None)[0]
            fname = 'card_frame_%s_180x240.png' % r
            save(idx, os.path.join(OUT, 'cards', 'frames', fname))
            win = window_of(idx >= 0)
            ys, xs = np.nonzero(win)
            mf['frames'][r] = dict(file=fname, window=[int(xs.min()), int(ys.min()), int(xs.max() - xs.min() + 1),
                                                       int(ys.max() - ys.min() + 1)])
            pairs.append((frames[r], idx))
        sheet(pairs, 5, 2, os.path.join(REVIEW, 'b04_16_17_card_frames_before_after.png'))
    # badges and the crown
    k = 'b04_18_rarity_badges_mythic_grailed'
    if os.path.isdir(pkg(k)):
        items = items_of(k)
        mf = from_art('icons/rarity/rarity.json')
        pairs = []
        for r in NEW_TIERS:
            ramps, keep, *rules = BADGES[r]
            raw = in_icon(items[r + '_badge'])
            idx = clean_set('icon', 'badge_' + r, [raw], ramps, 16, keep=keep, rules=rules[0] if rules else None)[0]
            fname = 'rarity_%s_48.png' % r
            save(idx, os.path.join(OUT, 'icons', 'rarity', fname))
            mf['emblems'][r] = fname
            pairs.append((raw, idx))
        crown = items['godly_head_crown']
        idx = clean_set('icon', 'godly_head_crown', [crown], CROWN_RAMPS, 16, thin=True)[0]
        h, w = crown.shape[:2]
        save(idx, os.path.join(OUT, 'story', 'godly_crown', 'godly_head_crown_%dx%d.png' % (w, h)))
        cm = manifest('story/godly_crown/godly_crown.json')
        cm.clear()
        cm.update(file='godly_head_crown_%dx%d.png' % (w, h), size=[w, h], source=k + '.png',
                  note='The crown a Godly Head wears: white gold, five sprout-leaf points and a pearl, the same crown as '
                       'on the Godly badge and frame. Placed by hand on top of the head in every pose of the four Heads '
                       'who can be crowned; no new prompt is needed.')
        pairs.append((in_icon(crown), in_icon(idx)))
        sheet(pairs, 6, 4, os.path.join(REVIEW, 'b04_18_badges_crown_before_after.png'))
    # bursts
    k = 'b04_19_reveal_bursts_mythic_grailed'
    if os.path.isdir(pkg(k)):
        items = items_of(k)
        mf = from_art('effects/reveal/bursts.json')
        pairs = []
        for r in NEW_TIERS:
            ramps, what = BURSTS[r]
            raws = [items['%s_%d' % (r, i)] for i in range(1, 5)]
            idxs, st = snap_many(raws, ramps | INKSET)
            dropped = 0
            for i in range(4):
                idxs[i], n = drop_lone_ink(idxs[i])
                dropped += n
            idxs = apply_plan(idxs, merge_plan(idxs, 16))
            files = []
            for i, (idx, step) in enumerate(zip(idxs, BURST_STEPS)):
                fname = '%s_%s_%02d_%s_64.png' % (r, what, i + 1, step)
                save(idx, os.path.join(OUT, 'effects', 'reveal', fname))
                files.append(fname)
            mf['bursts'][r] = dict(what=what, frames=files, frame=[64, 64], origin=[32, 32])
            note('fx', 'burst_%s (4 frames)' % r, idxs, st, 0, 16, lone_dark_pixels_removed=dropped)
            pairs += list(zip(raws, idxs))
        sheet(pairs, 4, 4, os.path.join(REVIEW, 'b04_19_bursts_before_after.png'))
    # every rarity file now lists the whole ladder
    for rel in ('cards/frames/frames.json', 'icons/rarity/rarity.json', 'effects/reveal/bursts.json'):
        mf = manifest(rel)
        if not mf:
            continue
        key = next(k for k in ('frames', 'emblems', 'bursts') if k in mf)
        mf[key] = {r: mf[key][r] for r in LADDER if r in mf[key]}   # listed in ladder order, like order
        done = mf[key]
        mf['order'] = [r for r in LADDER if r in done]
        mf['to_come'] = [r for r in LADDER if r not in done]
        if rel.startswith('effects') and not mf['to_come']:
            mf['note'] = ('One burst per rarity, four frames: start, expand, peak, scatter. Played at the Burst beat of '
                          'the reveal ladder (style bible section 19). The game adds the light, rays, beams and colour '
                          'flood around them. Common to Exotic are 48x48 (frame and origin at the top); the five top '
                          'rarities are bigger, 64x64, and give their own frame and origin.')
        elif not mf['to_come']:
            mf['note'] = mf['note'].replace('; the five in to_come arrive with Asset Batch 4', '')



workers()
managers()
baron()
mayor_crowning()
event_emblems()
fair_dressing()
rarity_kit()
for rel, data in MANIFESTS.items():
    os.makedirs(os.path.dirname(os.path.join(OUT, rel)), exist_ok=True)
    json.dump(data, open(os.path.join(OUT, rel), 'w'), indent=1)
rooms()
for rel, data in MANIFESTS.items():
    os.makedirs(os.path.dirname(os.path.join(OUT, rel)), exist_ok=True)
    json.dump(data, open(os.path.join(OUT, rel), 'w'), indent=1)
os.makedirs(REVIEW, exist_ok=True)
json.dump(REPORT, open(os.path.join(REVIEW, 'report_b04.json'), 'w'), indent=1)
for r in REPORT:
    print('%-5s %-46s %3dx%-3d colours %2d -> %2d (budget %d %s)%s outline %3d  move mean %.3f max %.3f%s' % (
        r['cls'], r['name'][:46], r['size'][0], r['size'][1], r['source_colours'], r['colours'], r['budget'],
        'ok' if r['within_budget'] else 'OVER', (' person %d' % r['person_colours']) if 'person_colours' in r else '',
        r['outline_pixels_fixed'], r['mean_move'], r['max_move'],
        (' kept inside %s' % r['kept_inside']) if r.get('kept_inside') else ''))
