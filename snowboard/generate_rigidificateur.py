"""Rigidificateur de languette pour boots de snowboard Salomon -> STL.

Copie du rigidificateur Decathlon (Dreamscape) :
  - contour relevé par traitement d'image sur la photo produit (fichier
    contour_M.csv, en mm, taille M = 115 mm de large) : ailes hautes et longues
    avec un creux en V, jambes basses plus courtes avec un creux en U, côtés
    à pans coupés, contour légèrement asymétrique comme l'original ;
  - 2 rainures longues sur la face avant et la fente centrale (ouverte au
    milieu seulement), aux positions relevées sur la photo ;
  - pli d'environ 45° à la cheville (profil rouge du schéma Decathlon) ;
  - logos et marquages de l'original non reproduits.
La pièce gauche est le miroir de la droite (celle de droite sur la photo).

Repère : x = largeur, y = hauteur (0 = bas, bout des jambes), z = épaisseur
(z = 0 côté chausson/tibia, rainures sur la face z = ep).

Usage :
  python3 generate_rigidificateur.py --taille M            # gauche + droite
  python3 generate_rigidificateur.py --taille M --pli 0    # à plat
"""
import argparse
import os
import numpy as np
from manifold3d import CrossSection, Manifold
import trimesh

# Facteur d'échelle par rapport à la taille M (115 x 196 mm)
TAILLES = {
    "S": 0.92,  # mondopoint 24 - 26   (EU 38 - 41)
    "M": 1.00,  # mondopoint 26.5 - 28.5 (EU 41,5 - 44,5)
    "L": 1.07,  # mondopoint 29 - 31   (EU 45 - 48)
}

p = argparse.ArgumentParser()
p.add_argument("--taille", choices=TAILLES, default="M")
p.add_argument("--ep", type=float, default=2.0, help="épaisseur de la plaque (mm)")
p.add_argument("--rainure", type=float, default=0.7, help="profondeur des rainures (mm), 0 = sans")
p.add_argument("--echelle-largeur", type=float, default=1.0, help="ajuste la largeur seule")
p.add_argument("--echelle-hauteur", type=float, default=1.0, help="ajuste la hauteur seule")
p.add_argument("--pli", type=float, default=45.0, help="angle du pli à la cheville (°), 0 = plaque plate")
p.add_argument("--rayon-pli", type=float, default=30.0, help="rayon du pli (mm)")
p.add_argument("--hauteur-pli", type=float, default=70.0, help="début du pli, mesuré depuis le bas (mm, taille M)")
p.add_argument("--out", default=None)
a = p.parse_args()

k = TAILLES[a.taille]
sx, sy = k * a.echelle_largeur, k * a.echelle_hauteur
T = a.ep

ICI = os.path.dirname(os.path.abspath(__file__))
CONTOUR = np.loadtxt(os.path.join(ICI, "contour_M.csv"), delimiter=",")


def contour():
    pts = CONTOUR * [sx, sy]
    cs = CrossSection([pts])
    if cs.area() < 0:
        cs = CrossSection([pts[::-1]])
    return cs


def trait(points, largeur):
    """Bande arrondie de `largeur` le long d'une polyligne (coordonnées taille M)."""
    pts = np.array(points, float) * [sx, sy]
    cs = CrossSection()
    for p0, p1 in zip(pts[:-1], pts[1:]):
        v = p1 - p0
        n = np.array([-v[1], v[0]]) / np.linalg.norm(v) * largeur / 2
        cs = cs + CrossSection([np.array([p0 - n, p1 - n, p1 + n, p0 + n])])
        cs = cs + CrossSection.circle(largeur / 2, 16).translate(tuple(p1))
    return cs + CrossSection.circle(largeur / 2, 16).translate(tuple(pts[0]))


plaque = Manifold.extrude(contour(), T)

# Rainures relevées sur la photo (face avant)
RAINURES = [
    [(-31.6, 138.5), (-20.6, 106.9), (-19.9, 99.3), (-20.6, 73.2), (-30.1, 49.1)],
    [(31.6, 135.9), (22.7, 120.0), (15.7, 106.9), (13.9, 91.2), (13.9, 75.3), (21.2, 46.3)],
    [(-3.1, 96.7), (-3.1, 52.8)],  # fente centrale (partie non débouchante)
]
if a.rainure > 0:
    for courbe in RAINURES:
        r = trait(courbe, 1.2)
        plaque = plaque - Manifold.extrude(r, a.rainure + 1).translate((0, 0, T - a.rainure))

# Fente centrale débouchante (au milieu de la rainure centrale)
f = trait([(-3.1, 67.7), (-3.1, 88.3)], 1.8)
plaque = plaque - Manifold.extrude(f, T + 2).translate((0, 0, -1))

# Pli à la cheville (profil en rouge sur le schéma Decathlon) : le haut reste
# droit sur le tibia, le bas part vers l'avant sur le cou-de-pied. Centre du pli
# côté coque (z > 0) : la face chausson épouse le creux de la cheville.
if a.pli > 0:
    th, R, yb = np.radians(a.pli), a.rayon_pli, a.hauteur_pli * sy
    plaque = plaque.refine_to_length(1.5)

    def plier(pts):
        x, y, z = pts[:, 0], pts[:, 1], pts[:, 2]
        s_ = np.clip(yb - y, 0, None)          # distance sous le début du pli
        phi = np.minimum(s_ / R, th)
        reste = np.clip(s_ - R * th, 0, None)  # partie droite après le pli
        Y = np.where(s_ > 0, yb - (R - z) * np.sin(phi) - reste * np.cos(th), y)
        Z = np.where(s_ > 0, R - (R - z) * np.cos(phi) + reste * np.sin(th), z)
        return np.column_stack([x, Y, Z])

    plaque = plaque.warp_batch(plier)

def exporter(man, nom):
    m = man.to_mesh()
    tm = trimesh.Trimesh(vertices=np.asarray(m.vert_properties)[:, :3], faces=np.asarray(m.tri_verts))
    tm.export(nom)
    bb = tm.bounds
    print(f"{nom}: étanche={tm.is_watertight}, volume={tm.volume/1000:.1f} cm3, "
          f"encombrement={np.round(bb[1]-bb[0], 1)} mm, poids PETG ~{tm.volume/1000*1.27:.0f} g")


base = a.out or f"rigidificateur_salomon_{a.taille}" + ("_plat" if a.pli <= 0 else "")
exporter(plaque, f"{base}_droite.stl")   # pièce de droite sur la photo
exporter(plaque.mirror((1, 0, 0)), f"{base}_gauche.stl")
