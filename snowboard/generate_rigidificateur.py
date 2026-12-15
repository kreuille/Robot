"""Rigidificateur de languette en X pour boots de snowboard Salomon -> STL.

Forme reprise des photos du rigidificateur Decathlon (Dreamscape) :
  - plaque fine en X : 2 ailes en haut (sur le tibia), taille étroite
    (au pli de la cheville), 2 jambes en bas (sur le cou-de-pied) ;
  - profil pré-plié (schéma Decathlon) : partie haute droite sur le tibia,
    pli d'environ 45° à la cheville, jambes vers l'avant sur le cou-de-pied ;
    la taille étroite et la fente centrale gardent un peu de jeu au pli ;
  - 2 rainures courbes sur la face avant (comme l'original) et une fente
    centrale ajourée ;
  - se glisse dans la languette, entre le chausson et la languette de la coque
    (les Salomon n'ont pas de poche : la coque et les lacets/BOA la tiennent).

Repère : x = largeur, y = hauteur (0 = bas, bout des jambes), z = épaisseur
(z = 0 côté chausson/tibia, rainures sur la face z = ep).

Usage :
  python3 generate_rigidificateur.py --taille M
  python3 generate_rigidificateur.py --taille L --ep 2.4
  python3 generate_rigidificateur.py --taille M --echelle-largeur 0.9
"""
import argparse
import numpy as np
from manifold3d import CrossSection, Manifold, JoinType
import trimesh

# Facteur d'échelle par rapport à la taille M (≈ 114 x 200 mm)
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
p.add_argument("--hauteur-pli", type=float, default=95.0, help="début du pli, mesuré depuis le bas (mm, taille M)")
p.add_argument("--out", default=None)
a = p.parse_args()

k = TAILLES[a.taille]
sx, sy = k * a.echelle_largeur, k * a.echelle_hauteur
T = a.ep
RND = JoinType.Round

# Demi-contour (côté droit, x >= 0) de la taille M, du creux du bas au creux du haut.
DEMI = [
    (0, 72),                        # creux entre les 2 jambes
    (6, 58), (12, 30), (16, 6), (22, 1),
    (40, 0), (53, 2), (57, 10),     # bout de la jambe droite
    (57, 40), (52, 58), (42, 80),   # remontée vers la taille
    (38, 98),                       # taille (la plus étroite, ~76 mm)
    (41, 115), (50, 132), (57, 152), (58, 180),
    (54, 193), (44, 198), (34, 196), (28, 188),  # haut de l'aile droite
    (18, 165), (8, 142),
    (0, 129),                       # creux entre les 2 ailes
]


def chaikin(pts, n=3):
    """Lisse un contour fermé (coupe des coins de Chaikin)."""
    for _ in range(n):
        q = np.roll(pts, -1, axis=0)
        pts = np.column_stack([0.75 * pts + 0.25 * q, 0.25 * pts + 0.75 * q]).reshape(-1, 2)
    return pts


def contour():
    d = np.array(DEMI, float)
    gauche = d[-2:0:-1] * [-1, 1]       # miroir, sans répéter les 2 creux
    pts = np.vstack([d, gauche])
    pts = chaikin(pts) * [sx, sy]
    cs = CrossSection([pts])
    return cs.offset(-3, RND).offset(3, RND, quality=24)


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

# Rainures courbes sur la face avant (de l'aile vers la jambe, de chaque côté)
if a.rainure > 0:
    courbe = [(38, 172), (31, 148), (25, 122), (23, 100), (25, 80), (29, 60), (34, 40)]
    for s in (1, -1):
        r = trait([(s * x, y) for x, y in courbe], 1.2)
        plaque = plaque - Manifold.extrude(r, a.rainure + 1).translate((0, 0, T - a.rainure))

# Fente centrale ajourée (3 fentes traversantes) : point de pliage à la cheville
for y0, y1 in [(80, 91), (96, 107), (112, 122)]:
    f = trait([(0, y0), (0, y1)], 1.6)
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

m = plaque.to_mesh()
tm = trimesh.Trimesh(vertices=np.asarray(m.vert_properties)[:, :3], faces=np.asarray(m.tri_verts))
out = a.out or f"rigidificateur_salomon_{a.taille}.stl"
tm.export(out)
bb = tm.bounds
print(f"{out}: étanche={tm.is_watertight}, volume={tm.volume/1000:.1f} cm3, "
      f"encombrement={np.round(bb[1]-bb[0], 1)} mm, poids PETG ~{tm.volume/1000*1.27:.0f} g")
