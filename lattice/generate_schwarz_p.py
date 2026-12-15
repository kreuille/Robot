"""Génère une pièce lattice TPMS Schwarz-P (coque) de 30 x 30 x 10 mm en STL.

Usage : python3 generate_lattice.py [--cell 10] [--thickness 0.35] [--res 0.1]
"""
import argparse
import numpy as np
from skimage.measure import marching_cubes
import trimesh

p = argparse.ArgumentParser()
p.add_argument("--sx", type=float, default=30.0)
p.add_argument("--sy", type=float, default=30.0)
p.add_argument("--sz", type=float, default=10.0)
p.add_argument("--cell", type=float, default=10.0, help="taille de cellule (mm)")
p.add_argument("--thickness", type=float, default=0.35, help="épaisseur de paroi (valeur iso, ~0.35 = ~1.2 mm)")
p.add_argument("--res", type=float, default=0.2, help="résolution de la grille (mm)")
p.add_argument("--zphase", type=float, default=0.25, help="décalage de phase en Z (fraction de cellule)")
p.add_argument("--out", default="schwarz_p_30x30x10.stl")
a = p.parse_args()

pad = 2 * a.res + 0.0371  # décalage : évite des zéros exacts sur la grille (triangles dégénérés)
xs = np.arange(-a.sx / 2 - pad, a.sx / 2 + pad + a.res / 2, a.res)
ys = np.arange(-a.sy / 2 - pad, a.sy / 2 + pad + a.res / 2, a.res)
zs = np.arange(-a.sz / 2 - pad, a.sz / 2 + pad + a.res / 2, a.res)
X, Y, Z = np.meshgrid(xs, ys, zs, indexing="ij")

k = 2 * np.pi / a.cell
# Schwarz P : cos x + cos y + cos z = 0 ; coque = |f| < t (normalisé par le gradient)
f = np.cos(k * X) + np.cos(k * Y) + np.cos(k * Z + 2 * np.pi * a.zphase)
g = k * np.sqrt(np.sin(k * X) ** 2 + np.sin(k * Y) ** 2 + np.sin(k * Z + 2 * np.pi * a.zphase) ** 2) + 1e-6
sheet = (np.abs(f) - a.thickness) / np.maximum(g, k * 0.5)  # ~distance signée (mm)

# Boîte englobante (distance signée), intersection = max
box = np.maximum.reduce([np.abs(X) - a.sx / 2, np.abs(Y) - a.sy / 2, np.abs(Z) - a.sz / 2])
field = np.maximum(sheet, box)

verts, faces, _, _ = marching_cubes(field, level=0.0, spacing=(a.res,) * 3)
verts += np.array([xs[0], ys[0], zs[0]])
verts -= verts.min(axis=0)  # coin à l'origine, posé sur z=0

mesh = trimesh.Trimesh(verts, faces, process=True)
# supprime les fragments parasites (slivers) laissés par marching cubes
parts = mesh.split(only_watertight=False)
mesh = max(parts, key=lambda m: m.area)
trimesh.repair.fix_normals(mesh)
mesh.export(a.out)
mesh = trimesh.load(a.out)  # relecture : vérifie le fichier réellement écrit
parts = mesh.split(only_watertight=False)
print(f"{a.out}: {len(mesh.faces)} triangles, dims = {mesh.extents.round(2)} mm, "
      f"étanche = {mesh.is_watertight}, volume = {mesh.volume:.0f} mm3, composants = {len(parts)}")
