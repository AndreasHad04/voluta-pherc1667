"""The number of the turn at every place of a scroll, also between the turns.

    python turnmap.py MAP.zarr SEGMENT ...        which turns your tifxyz segments lie on, and every place where one goes over to another sheet
    python turnmap.py MAP.zarr Z Y X              the number at a point

    import turnmap
    m = turnmap.Map('PHerc1667_turnmap.zarr')
    number, mask = m.at(points)                   points (n, 3) as z y x, nan where the map has no number
    number, mask = m.cube((z, y, x), 256, level=2)     a cube of 256 voxels a side, corner and voxels of that level of the scan

Coordinates are full resolution voxels of the scan that m.card names (segments in voxels of level 2: --level 2).
Whole numbers lie on the turns of this release, 7.4 is four tenths of the way from turn 7 to turn 8. The numbers grow outwards.
Along one sheet the number stays the same all the way round and changes by one at the seam, a ray from the centre of the scroll.
mask: 1 a turn beside the place is marked as not sure, 2 there is a turn missing between, 4 the gap is unusually wide. The bits add up.

The map knows my turns and nothing else. Where a turn of mine has jumped the map is wrong there too, so look at the scan before you
cut a segment because of it. Needs numpy, scipy, tifffile and zarr."""
import argparse
import csv
from pathlib import Path

import numpy as np
import tifffile
import zarr
from scipy import ndimage

CORNERS = np.array(list(np.ndindex(2, 2, 2)))


class Map:
    def __init__(self, path):
        path = next((f.parent for f in [Path(path) / '.zgroup', *Path(path).glob('*.zarr/.zgroup')] if f.is_file()), None)     # some programs unpack into one folder more
        if path is None:
            raise SystemExit(f'no number map there. Unpack PHerc1667_turnmap.zarr.zip and give the folder that ends in .zarr')
        g = zarr.open_group(str(path), mode='r')
        self.card = dict(g.attrs)
        self.number, self.mask = g['number'][:], g['mask'][:]
        self.centre, self.seam = g['centre'][:], g['seam'][:]
        self.cell, self.first, self.scale = self.card['cell'], np.array(self.card['first_cell_zyx'], float), self.card['scale']
        self.z = self.first[0] + self.cell * np.arange(len(self.number))
        self.told = self.card['no_number']

    def angle(self, p):
        """angle round the centre of the scroll in parts of a full turn, 0 at the seam"""
        z = p[..., 0]
        y, x = (np.interp(z, self.z, self.centre[:, k]) for k in (0, 1))
        s = np.arctan2(np.interp(z, self.z, np.sin(self.seam)), np.interp(z, self.z, np.cos(self.seam)))
        return self.card['sense'] * (np.arctan2(p[..., 1] - y, p[..., 2] - x) - s) / (2 * np.pi) % 1

    def at(self, p, block=200_000):
        p = np.atleast_2d(np.asarray(p, float))
        if len(p) > block:                                                  # a big segment would take several GB at once
            n, k = zip(*(self.at(p[i:i + block]) for i in range(0, len(p), block)))
            return np.concatenate(n), np.concatenate(k)
        out, why = np.full(len(p), np.nan), np.zeros(len(p), np.uint8)
        f = (p - self.first) / self.cell
        i = np.floor(f).astype(int)
        ok = ((i >= 0) & (i + 1 < self.number.shape)).all(1)
        p, i, f = p[ok], i[ok], (f - i)[ok]
        if not len(p):
            return out, why
        c = i[:, None] + CORNERS
        v = self.number[tuple(np.moveaxis(c, -1, 0))].astype(float)
        have = v != self.told
        v /= self.scale
        # a cell on the other side of the seam has the number of the next turn
        v -= self.card['step_at_the_seam'] * np.round(self.angle(p)[:, None] - self.angle(self.first + self.cell * c))
        w = np.prod(np.where(CORNERS, f[:, None], 1 - f[:, None]), -1) * have
        best = w.argmax(1)[:, None]
        w = w * (np.abs(v - np.take_along_axis(v, best, 1)) < .75)          # cells that belong to another sheet stay out
        s = w.sum(1)
        n = np.where(s > .4, (w * np.where(have, v, 0)).sum(1) / np.maximum(s, 1e-9), np.nan)
        out[ok] = n
        why[ok] = np.where(np.isfinite(n), self.mask[tuple(np.take_along_axis(c, best[..., None], 1)[:, 0].T)], 0)
        return out, why

    def cube(self, low, side, level=0):
        """LOW and SIDE in voxels of a level of the scan"""
        s = 2 ** level
        a = [(l + np.arange(side)) * s + (s - 1) / 2 for l in low]
        n, k = np.empty((side,) * 3, np.float32), np.empty((side,) * 3, np.uint8)
        y, x = np.meshgrid(a[1], a[2], indexing='ij')
        for j, z in enumerate(a[0]):
            q, w = self.at(np.stack([np.full(y.size, z), y.ravel(), x.ravel()], 1))
            n[j], k[j] = q.reshape(side, side), w.reshape(side, side)
        return n, k


def load(folder, level=0):
    if not (Path(folder) / 'z.tif').is_file():
        raise SystemExit(f'{folder}: no x.tif, y.tif and z.tif there')
    q = np.stack([tifffile.imread(Path(folder) / f'{c}.tif').astype(float) for c in 'zyx'], -1)
    ok = (q > 0).all(-1)
    s = 2 ** level
    return q * s + (s - 1) / 2, ok


def follow(a, ok):
    """the angle followed along the surface, row by row and then from row to row, holes stepped over"""
    t, last = np.full(a.shape, np.nan), None
    s = .65 * np.nan_to_num(np.nanmedian((np.diff(a, axis=1) + .5) % 1 - .5))     # about the usual step of the angle a column, for the holes
    for r in np.flatnonzero(ok.any(1)):
        c = np.flatnonzero(ok[r])
        t[r, c] = np.unwrap(a[r, c] - s * c, period=1) + s * c
        if last is not None:
            g = np.nanmedian(t[r] - last) if np.isfinite(t[r] - last).any() else 0
            t[r] -= np.round(g)
        last = np.where(np.isfinite(t[r]), t[r], last if last is not None else np.nan)
    return t


def check(m, q, ok, least=1.):
    """what the map says about a segment: number at every node, how many turns each node lies beside the sheet of the segment, places of LEAST mm2 or more. A place is called sure when the mask of the map is 0 on more than half of it"""
    n, w0 = np.full(ok.shape, np.nan), np.zeros(ok.shape, bool)
    n[ok], w0[ok] = (lambda n, k: (n, k == 0))(*m.at(q[ok]))                 # the number, and where the mask says nothing against it
    a = np.where(ok, m.angle(q), np.nan)
    v = np.round(n + m.card['step_at_the_seam'] * (a - follow(a, ok)))       # one number as long as the segment stays on its sheet
    f = np.isfinite(v)
    if f.sum() < 20:
        return None
    kinds = np.unique(v[f])
    e = [np.nanmedian(np.linalg.norm(np.diff(np.where(ok[..., None], q, np.nan), axis=k), axis=-1)) * m.card['voxel_um'] / 1000 for k in (0, 1)]
    wide = max(3, round(1.08 / e[0]))                                        # about 1.1 mm, 7 nodes of a team sheet
    most, pick = np.zeros(v.shape, np.float32), np.full(v.shape, np.nan)
    for k in kinds:                                                          # a single node counts only with its neighbours
        share = ndimage.uniform_filter((v == k).astype(np.float32), wide)
        up = share > most
        most[up], pick[up] = share[up], k
    v = np.where(f, pick, np.nan)
    beside = v - np.median(v[f])
    places = []
    for k in np.unique(beside[f]):
        if k == 0:
            continue
        lab, c = ndimage.label(beside == k)
        for j in np.flatnonzero(np.bincount(lab.ravel(), minlength=c + 1)[1:] * e[0] * e[1] >= least) + 1:
            w = np.argwhere(lab == j)
            r = w[np.abs(w - w.mean(0)).sum(1).argmin()]
            places.append((len(w) * e[0] * e[1], int(k), *(int(round(c)) for c in q[tuple(r)]), *map(int, r), 'sure' if w0[lab == j].mean() > .5 else 'unsure'))
    return dict(number=n, beside=beside, clear=w0, cm2=f.sum() * e[0] * e[1] / 100, told=f.sum() / ok.sum(), first=np.percentile(n[f], 1), last=np.percentile(n[f], 99), same=(beside[f] == 0).mean(), places=sorted(places, reverse=True))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('map')
    p.add_argument('what', nargs='+', help='Z Y X, or folders of segments')
    p.add_argument('--level', type=int, default=0, help='level of the scan the segments are in')
    p.add_argument('--least', type=float, default=2., help='smallest place that is told, mm2')
    p.add_argument('--csv', help='write all places into this file')
    a = p.parse_args()
    a.what = [w.rstrip(',') for w in a.what]                                 # VC3D writes its places with commas
    m = Map(a.map)
    if len(a.what) == 3 and not Path(a.what[0]).exists():
        s = 2 ** a.level
        n, k = m.at([[float(v) * s + (s - 1) / 2 for v in a.what]])
        print('at z {} y {} x {}:'.format(*a.what), 'no number here' if np.isnan(n[0]) else f'{n[0]:.2f}, so turn {n[0]:.0f} is nearest, mask {k[0]}')
        return
    rows = []
    for d in map(Path, a.what):
        r = check(m, *load(d, a.level), a.least)
        if r is None:
            print(f'{d.name}: the map has no number there. Voxels of level 2 need --level 2')
            continue
        print(f'{d.name}: {r["cm2"]:.1f} cm2 with a number ({100 * r["told"]:.0f}%), from {r["first"]:.1f} to {r["last"]:.1f}, {100 * r["same"]:.1f}% on one sheet')
        if r['same'] < .4:
            print('  It does not follow the sheets of this scroll. Is it in full resolution voxels of the scan', m.card['volume'], 'or is --level missing?')
            continue
        for mm, k, z, y, x, i, j, sure in r['places']:
            print(f'  {mm:7.1f} mm2 lies {abs(k)} turn{"s" * (abs(k) > 1)} {"further out" if k > 0 else "further in"}, z y x {z} {y} {x}, row {i} column {j}, {sure}')
            rows.append([d.name, f'{mm:.1f}', k, z, y, x, i, j, sure])
    if a.csv:
        with open(a.csv, 'w', newline='') as f:
            csv.writer(f).writerows([['segment', 'mm2', 'turns_beside', 'z', 'y', 'x', 'row', 'column', 'map']] + rows)


if __name__ == '__main__':
    main()
