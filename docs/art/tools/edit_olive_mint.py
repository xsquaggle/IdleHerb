"""Hand edit after clean_batch04.py: Olive Ledger's bunch of mint in her big-moment frame.

Batch 4 image 9 drew the mint in pose 4 as one flat leaf with pointed leaflets fanning from a point, which reads
as the wrong plant (hemp art rules: never a lone fan leaf). This script removes it and draws a bunch of mint in her
raised fist instead: three short stems, each with pairs of small round leaves and a tuft on top, in the leaf ramp
with an ink outline. It only touches pixels above and to the right of her fist, and it can be run again safely.

Usage: python3 edit_olive_mint.py art/actors/w2_floor02_manager
"""
import os
import sys
import numpy as np
from PIL import Image

FILE = '04_big_moment_96x96.png'
INK = (0x1A, 0x10, 0x24)
DARK, MID, LIGHT = (0x1D, 0x5A, 0x38), (0x35, 0x85, 0x3A), (0x6B, 0xB5, 0x36)   # leaf-2, leaf-3, leaf-4
WOOD1 = (0x3B, 0x1D, 0x29)
LEAVES = {(0xB9, 0x78, 0x1A), DARK, MID, LIGHT}   # what the old mint was painted in (gold-2 and the leaf greens)
FIST_TOP = 46        # the outline row on top of her fist
STEMS = [((79, 46), (79, 33)), ((78, 46), (74, 36)), ((80, 46), (85, 37))]
# (x, y, side): a round leaf beside a stem, side -1 to the left, +1 to the right
PAIRS = [(79, 41, -1), (79, 41, 1), (79, 37, -1), (79, 37, 1),
         (76, 41, -1), (75, 38, 1), (83, 42, 1), (84, 39, -1)]
TUFTS = [(79, 32), (74, 35), (85, 36)]


def line(a, b):
    (x0, y0), (x1, y1) = a, b
    n = max(abs(x1 - x0), abs(y1 - y0))
    return [(round(x0 + (x1 - x0) * t / n), round(y0 + (y1 - y0) * t / n)) for t in range(n + 1)]


def draw_mint():
    """The new bunch as {(x, y): colour}, without its outline."""
    px = {}
    for a, b in STEMS:
        for p in line(a, b):
            px[p] = DARK
    for x, y, side in PAIRS:
        # a leaf two pixels wide and two tall, one pixel off the stem: light on top, dark below
        x0 = x + side if side > 0 else x - 2
        for dx in (0, 1):
            px[(x0 + dx, y - 1)] = LIGHT if (dx == 0) == (side < 0) else MID
            px[(x0 + dx, y)] = MID if dx == (0 if side > 0 else 1) else DARK
        px[(x0 + (2 if side > 0 else -1), y - 1)] = MID     # the round tip
    for x, y in TUFTS:
        for dx, dy, c in [(0, -2, LIGHT), (-1, -1, LIGHT), (0, -1, MID), (1, -1, MID),
                          (-1, 0, MID), (0, 0, MID), (1, 0, DARK)]:
            px[(x + dx, y + dy)] = c
    return px


def main(folder):
    path = os.path.join(folder, FILE)
    im = np.array(Image.open(path).convert('RGBA'))
    h, w = im.shape[:2]
    # 1. take the old mint away: leaf-coloured pixels above the fist line or right of the fist, then any ink that
    #    no longer borders anything but other ink or nothing
    region = np.zeros((h, w), bool)
    region[24:FIST_TOP, 68:] = True
    region[FIST_TOP:52, 84:] = True
    region[FIST_TOP, 79:84] = True
    rgb = [tuple(p) for p in im[..., :3].reshape(-1, 3)]
    leafy = np.array([c in LEAVES for c in rgb]).reshape(h, w) & (im[..., 3] > 0)
    # above the fist nothing but the mint reaches x 68, so its dark brown shading (wood-1) goes too
    leafy[:FIST_TOP] |= np.array([c == WOOD1 for c in rgb]).reshape(h, w)[:FIST_TOP]
    im[region & leafy] = 0
    for _ in range(3):
        op = im[..., 3] > 0
        ink = op & np.all(im[..., :3] == INK, -1)
        p = np.pad(op & ~ink, 1)
        near = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:] | \
            p[:-2, :-2] | p[:-2, 2:] | p[2:, :-2] | p[2:, 2:]
        im[region & ink & ~near] = 0
    # 2. draw the new bunch where it is empty, then its outline
    new = draw_mint()
    for (x, y), c in new.items():
        if im[y, x, 3] == 0 or (y < FIST_TOP + 1 and region[y, x]):
            im[y, x] = c + (255,)
    op = im[..., 3] > 0
    for (x, y) in new:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            xx, yy = x + dx, y + dy
            if 0 <= xx < w and 0 <= yy < h and not op[yy, xx]:
                im[yy, xx] = INK + (255,)
    Image.fromarray(im, 'RGBA').save(path)


if __name__ == '__main__':
    main(sys.argv[1])
