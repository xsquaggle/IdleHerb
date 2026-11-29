"""Hand edit: the floor 4 potter (`art/actors/w1_floor04_worker1/`) loses his big moustache.

Why: the fresh-eyes audit of the art pull request (2026-11-29, note 7) found that a stout man in a cap with a
big moustache and a bib apron read too close to a very well known game character. Every frame is redrawn
clean-shaven with a smile (an open laugh on the cheer frame) and rosy cheeks, using only colours the sprite
already had. The cap, apron and pose are unchanged.

Run after `clean_batch02.py`, which would bring the moustache back:
    python3 docs/art/tools/edit_floor04_potter.py art/actors/w1_floor04_worker1
Applying it twice gives the same pixels.
"""
import os
import sys

from PIL import Image

SYM = {'S': 'f9aa6e', 's': 'ce8752', 'n': 'edae7e', 'o': '1a1024', 'p': '5c2230', 'd': '3b1d29', 'i': '73412c',
       'k': '5e2c2a', 'f': 'a2603a', 'J': 'e97b3d', 'B': 'bc642b', 'D': 'c4532e', 't': 'ddb98c'}


def rgba(ch):
    if ch == '.':
        return (0, 0, 0, 0)
    h = SYM[ch]
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)


# Per frame: {row y: (first x, pixels)}; '.' is transparent, '_' leaves the pixel as it is.
F1 = {'rows': {
    24: (34, '______________s_____'),
    25: (34, '______________sSSSSso.'),
    26: (34, 'sSSBJSSSSSsssSSSJBSso.'),
    27: (34, 'sSSSSSSSpSSSSSpSSSSso.'),
    28: (34, 'SSSSSSSSSpppppSSSSSso.'),
    29: (34, 'SSSSSSSSSSssSSSSSSsJd'),
    30: (34, 'SSSsSSSSSSSSSSSSSSSfo'),
    31: (34, '_____SSSS_'),
}}
SPECS = {'01': F1, '02': F1}
F3 = {'rows': {
    17: (37, 'SSSfksSSJJSSSSSSsd.'),
    18: (37, 'SSffsfnSJJJsSSSSsd.'),
    19: (37, 'SSBSSSSSsssSSJJSso.'),
    20: (37, 'SJJSSSSSSSSSSSSSso.'),
    21: (37, 'SSSSSSSSSSSSSSSSso.'),
    22: (37, 'SSSSSSSSSSSSSSSSS'),
    23: (37, 'SSSSSppppppppSSSS'),
    24: (37, 'SSSSSpttttttpSSns'),
    25: (37, 'SSSsSpddddddpSSni'),
    26: (37, 'SSSSSSpJJJJpSSSBo'),
    27: (37, 'SSSSSSSppppSsSBo'),
}}
SPECS['03'] = F3
F4 = {'rows': {
    23: (57, '.'),
    24: (57, '..'),
    25: (43, 'SSSssSSSJJBo....'),
    26: (43, 'SJJSSSSSssSo....'),
    27: (43, 'SSSSSSSSSSSo....'),
    28: (43, 'SSSSSpSSSSpo....'),
    29: (43, 'SSSSSSppppSso...'),
    30: (43, 'SSSSSSssSSSso...'),
    31: (43, 'SSSSSSSSnSSso...'),
}}
SPECS['04'] = F4
F5 = {'rows': {
    20: (56, 'o...'),
    21: (56, 'o....'),
    22: (55, 'Do....'),
    23: (41, 'SSSSSSSSSSSSSSso....'),
    24: (41, 'SSSSSSSSSSSSSSSo...'),
    25: (41, 'SSSSSSSSSSSsssSo...'),
    26: (41, 'SSSJJSSpSSSSSpSo...'),
    27: (44, 'SSSSSpppppSSso.'),
    28: (44, 'SSSSSSsssSSSSo'),
}}
SPECS['05'] = F5
F6 = {'rows': {
    24: (52, 'o..'),
    25: (44, 'SSJJJJSso..'),
    26: (39, 'JJSSSSSsssSSSo...'),
    27: (39, 'SSSSSSSSSSSSSo..'),
    28: (39, 'SSSSSpSSSSSpSo..'),
    29: (39, 'SSSSSSpppppSSso'),
    30: (39, 'SSSSSSSsssSSSBo'),
    31: (41, 'SSSSSS'),
}}
SPECS['06'] = F6
F7 = {'rows': {
    22: (51, 'sSso..'),
    23: (40, 'SSSJSSSsssSSSso..'),
    24: (39, 'SSSSSSpSSSSpSSSo..'),
    25: (39, 'SSSSSSSppppSSSSo.'),
    26: (39, 'SSSSSSSSssSSSSSo.'),
    27: (40, 'SSSSSSSSSSS'),
    28: (43, 'SSS'),
}}
SPECS['07'] = F7
F8 = {'rows': {
    23: (56, '.'),
    24: (55, 'o..'),
    25: (41, 'SJJSSSSSsssSSo...'),
    26: (40, 'SSSSSSpSSSSSpSo...'),
    27: (40, 'SSSSSSSpppppSSo..'),
    28: (41, 'SSSSSSSsssSSSso'),
    29: (42, 'SSSSSSSSSSSss'),
    30: (43, 'SSS'),
}}
SPECS['08'] = F8
F9 = {'rows': {
    21: (53, 'o..'),
    22: (44, 'SSSBJDsSSo..'),
    23: (39, 'JJSSSSSSsssSSSo..'),
    24: (39, 'SSSSSSpSSSSSpSo.'),
    25: (39, 'SSSSSSSpppppSSo'),
    26: (39, 'SSSSSSSSsssSSSo'),
    27: (40, 'SSSSSSS'),
}}
SPECS['09'] = F9


def main(folder):
    names = sorted(f for f in os.listdir(folder) if f.endswith('.png'))
    done = 0
    for name in names:
        spec = SPECS.get(name[:2])
        if not spec:
            continue
        path = os.path.join(folder, name)
        im = Image.open(path).convert('RGBA')
        px = im.load()
        for y, (x0, row) in spec['rows'].items():
            for i, ch in enumerate(row):
                if ch != '_':
                    px[x0 + i, y] = rgba(ch)
        im.save(path)
        done += 1
    print('edited', done, 'frames')


if __name__ == '__main__':
    main(sys.argv[1])
