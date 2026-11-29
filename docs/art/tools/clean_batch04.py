"""Automatic clean-up pass for Asset Batch 4, Part 1 (Loomington, World 2): images 1 to 8 (two workers per room),
9 to 11 (the eight managers) and 13 (Mayor Thyme crowning a Head). Image 12 (Baron Fauxliage) is waiting for a redo.
An image runs when its folder is in UPLOAD_DIR.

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
"""
import sys
import os
import json
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cleanlib import (load, snap_many, merge_plan, apply_plan, outline, save, used, sheet, P_NAMES)  # noqa: E402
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


workers()
managers()
mayor_crowning()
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
