"""Rigidificateur de languette pour boots de snowboard Salomon -> STL.

Inspiré du « Flex Up » Dreamscape (Decathlon) : une plaque glissée dans la
languette qui ajoute ~2 points de flex. Les boots Salomon n'ont pas la poche
prévue pour ça, donc cette version :
  - se glisse entre le chausson et la languette de la coque
    (ou se fixe sur la languette du chausson) ;
  - a 2 paires de fentes pour une sangle velcro de 25 mm (haut et milieu) ;
  - est droite dans la longueur et juste légèrement arrondie dans la largeur
    (le tibia est quasi plat) ;
  - a des nervures côté coque, arrêtées avant le bas pour garder du
    mouvement au cou-de-pied ;
  - a des ajours dans le bas pour assouplir progressivement.

Repère à plat avant cintrage : x = largeur, y = hauteur (0 = bas, cou-de-pied),
z = épaisseur (z = 0 côté tibia, nervures vers +z, côté coque).

Usage :
  python3 generate_rigidificateur.py --taille M
  python3 generate_rigidificateur.py --taille L --ep 3.0 --nervure 2.5
"""
import argparse
import numpy as np
from manifold3d import CrossSection, Manifold, JoinType
import trimesh

TAILLES = {  # mondopoint Salomon -> (hauteur, largeur bas, largeur cheville, largeur haut)
    "S": (190.0, 46.0, 64.0, 70.0),   # 24 - 26   (EU 38 - 41)
    "M": (210.0, 50.0, 70.0, 76.0),   # 26.5 - 28.5 (EU 41,5 - 44,5)
    "L": (228.0, 54.0, 74.0, 80.0),   # 29 - 31   (EU 45 - 48)
}

p = argparse.ArgumentParser()
p.add_argument("--taille", choices=TAILLES, default="M")
p.add_argument("--ep", type=float, default=2.6, help="épaisseur de la plaque (mm)")
p.add_argument("--nervure", type=float, default=2.0, help="hauteur des nervures (mm), 0 = sans")
p.add_argument("--rt", type=float, default=250.0, help="rayon de cintrage dans la largeur (mm), 0 = plat")
p.add_argument("--rl", type=float, default=0.0, help="rayon de cintrage dans la longueur (mm), 0 = droit")
p.add_argument("--sangle", type=float, default=25.0, help="largeur de la sangle velcro (mm), 0 = sans fentes")
p.add_argument("--out", default=None)
a = p.parse_args()

H, Wb, Wc, Wh = TAILLES[a.taille]
T = a.ep
yc = 0.38 * H  # hauteur de la cheville (largeur max)


def contour():
    """Contour en goutte allongée : étroit en bas, large en haut, coins arrondis."""
    ys = np.linspace(0, H, 80)
    # largeur interpolée lissée bas -> cheville -> haut
    w = np.interp(ys, [0, yc, H], [Wb, Wc, Wh])
    right = np.column_stack([w / 2, ys])
    left = np.column_stack([-w[::-1] / 2, ys[::-1]])
    pts = np.vstack([right, left])
    cs = CrossSection([pts])
    r = 10.0
    return cs.offset(-r, join_type=_round()).offset(r, join_type=_round(), quality=48)


def _round():
    return JoinType.Round


def rect(x0, y0, w, h, r=1.5):
    c = CrossSection.square((w, h)).translate((x0, y0))
    return c.offset(-r, join_type=_round()).offset(r, join_type=_round(), quality=16)


plaque = Manifold.extrude(contour(), T)

# Nervures longitudinales (côté coque) : 3 nervures, de 30 mm du bas à 12 mm du haut
if a.nervure > 0:
    y0, y1, nw = 30.0, H - 12.0, 4.0
    for xo in (-0.27, 0.0, 0.27):
        xw = xo * Wc
        rib = Manifold.extrude(rect(xw - nw / 2, y0, nw, y1 - y0, r=1.9), a.nervure)
        rib = rib.translate((0, 0, T - 0.01))
        plaque = plaque + rib
plaque = plaque.as_original()

# Ajours dans le bas (assouplissement progressif vers le cou-de-pied)
trous = []
for yy, ww in [(9.0, 24.0), (19.0, 18.0)]:
    trous.append(Manifold.extrude(rect(-ww / 2, yy, ww, 5.0, r=2.4), 20).translate((0, 0, -5)))

# Fentes pour la sangle velcro (haut et sous la cheville)
if a.sangle > 0:
    fl, fe = a.sangle + 2.0, 4.0
    for yy in (H - 28.0, yc - 12.0):
        wloc = np.interp(yy, [0, yc, H], [Wb, Wc, Wh])
        xf = wloc / 2 - 6.0  # fentes près des bords, sangle qui passe derrière
        for s in (-1, 1):
            cs = rect(-fe / 2, -fl / 2, fe, fl, r=1.9)
            f = Manifold.extrude(cs, 20).translate((s * xf, yy, -5))
            trous.append(f)
for t in trous:
    plaque = plaque - t

# Raffinage avant cintrage
plaque = plaque.refine_to_length(2.0)

Rt, Rl = a.rt, a.rl


def cintrer_batch(pts):
    x, y, z = pts[:, 0], pts[:, 1], pts[:, 2]
    X, Y, Z = x, y, z
    if Rt > 0:  # cintrage transversal : léger arrondi, centre en z = -Rt
        th = x / Rt
        r = Rt + z
        X, Z = r * np.sin(th), r * np.cos(th) - Rt
    if Rl > 0:  # cintrage longitudinal autour du milieu, concave côté tibia
        ph = (y - H / 2) / Rl
        r2 = Rl + Z
        Y, Z = r2 * np.sin(ph) + H / 2, r2 * np.cos(ph) - Rl
    return np.column_stack([X, Y, Z])


plaque = plaque.warp_batch(cintrer_batch)

m = plaque.to_mesh()
tm = trimesh.Trimesh(vertices=np.asarray(m.vert_properties)[:, :3], faces=np.asarray(m.tri_verts))
out = a.out or f"rigidificateur_salomon_{a.taille}.stl"
tm.export(out)
bb = tm.bounds
print(f"{out}: étanche={tm.is_watertight}, volume={tm.volume/1000:.1f} cm3, "
      f"encombrement={bb[1]-bb[0]} mm, poids PETG ~{tm.volume/1000*1.27:.0f} g")
