"""Pièce lattice à barres (treillis) 30 x 30 x 10 mm -> STL.

Structure (d'après les photos) :
  - grille carrée de barres en haut et en bas (3 x 3 cadres) ;
  - grille décalée d'une demi-cellule au milieu de l'épaisseur
    (vue de dessus : 4 trous dans chaque cadre) ;
  - barres diagonales reliant chaque nœud haut/bas aux 4 nœuds du milieu
    (vue de côté : rangées de losanges).

Usage : python3 generate_struts.py [--r 1.0] [--n 3] [--res 0.15]
"""
import argparse
import numpy as np
from skimage.measure import marching_cubes
import trimesh

p = argparse.ArgumentParser()
p.add_argument("--L", type=float, default=30.0, help="côté (mm)")
p.add_argument("--H", type=float, default=10.0, help="épaisseur (mm)")
p.add_argument("--n", type=int, default=3, help="nombre de cellules par côté")
p.add_argument("--r", type=float, default=1.2, help="rayon des barres (mm)")
p.add_argument("--rd", type=float, default=1.0, help="rayon des diagonales (mm)")
p.add_argument("--blend", type=float, default=0.8, help="arrondi des nœuds (mm)")
p.add_argument("--res", type=float, default=0.15, help="résolution (mm)")
p.add_argument("--out", default="lattice_30x30x10.stl")
a = p.parse_args()

L, H, n, r = a.L, a.H, a.n, a.r
g = r + np.arange(n + 1) * (L - 2 * r) / n        # lignes de la grille haut/bas
m = (g[:-1] + g[1:]) / 2                           # lignes de la grille du milieu
zt, zb, zm = H - r, r, H / 2

segs = []  # (p0, p1, rayon)
for z in (zt, zb):
    for c in g:
        segs.append(((c, g[0], z), (c, g[-1], z), r))
        segs.append(((g[0], c, z), (g[-1], c, z), r))
for c in m:
    segs.append(((c, 0, zm), (c, L, zm), r))
    segs.append(((0, c, zm), (L, c, zm), r))
for z in (zt, zb):
    for i in range(n + 1):
        for j in range(n + 1):
            for di in (-1, 0):
                for dj in (-1, 0):
                    if 0 <= i + di < n and 0 <= j + dj < n:
                        segs.append(((g[i], g[j], z), (m[i + di], m[j + dj], zm), a.rd))

pad = 2 * a.res + 0.0371
xs = np.arange(-pad, L + pad, a.res)
zs = np.arange(-pad, H + pad, a.res)
X, Y, Z = np.meshgrid(xs, xs, zs, indexing="ij")
P = np.stack([X, Y, Z], -1).astype(np.float32)

k = a.blend
def smin(d1, d2):  # union arrondie (raccords lisses comme sur la pièce imprimée)
    h = np.clip(0.5 + 0.5 * (d2 - d1) / k, 0, 1)
    return d2 * (1 - h) + d1 * h - k * h * (1 - h)

d = np.full(X.shape, 1e3, np.float32)
for p0, p1, rad in segs:
    p0, p1 = np.array(p0, np.float32), np.array(p1, np.float32)
    lo = np.minimum(p0, p1) - rad - k - 1
    hi = np.maximum(p0, p1) + rad + k + 1
    ix = (xs >= lo[0]) & (xs <= hi[0]); iy = (xs >= lo[1]) & (xs <= hi[1]); iz = (zs >= lo[2]) & (zs <= hi[2])
    sl = np.ix_(ix, iy, iz)
    q = P[sl] - p0
    ab = p1 - p0
    t = np.clip((q @ ab) / (ab @ ab), 0, 1)
    ds = np.linalg.norm(q - t[..., None] * ab, axis=-1) - rad
    d[sl] = smin(ds, d[sl])

box = np.maximum.reduce([np.abs(X - L / 2) - L / 2, np.abs(Y - L / 2) - L / 2, np.abs(Z - H / 2) - H / 2])
field = np.maximum(d, box)

verts, faces, _, _ = marching_cubes(field, 0.0, spacing=(a.res,) * 3)
verts += np.array([xs[0], xs[0], zs[0]])
verts -= verts.min(axis=0)
mesh = trimesh.Trimesh(verts, faces, process=True)
mesh = max(mesh.split(only_watertight=False), key=lambda m_: m_.area)
trimesh.repair.fix_normals(mesh)
mesh.export(a.out)
mesh = trimesh.load(a.out)
print(f"{a.out}: {len(mesh.faces)} triangles, dims = {mesh.extents.round(2)} mm, "
      f"étanche = {mesh.is_watertight}, volume = {mesh.volume:.0f} mm3, "
      f"composants = {len(mesh.split(only_watertight=False))}, barres = {len(segs)}")
