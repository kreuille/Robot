# Rigidificateur de languette pour boots de snowboard Salomon

Copie du rigidificateur de languette Decathlon (Dreamscape). Cette plaque fine se glisse dans la languette et rend la boot plus raide d'environ 2 points de flex (5/10 → 7/10).

![aperçu](apercu.png)

- **Contour copié de la photo produit** par traitement d'image (`contour_M.csv`, en mm) :
  - en haut, 2 ailes longues séparées par un creux en V ;
  - au milieu, une taille étroite avec des côtés à pans coupés ;
  - en bas, 2 jambes **plus courtes**, séparées par un creux en U.
  
  Le contour est légèrement asymétrique, comme l'original. La pièce gauche est le miroir de la droite.
- **Rainures** : 2 rainures longues sur la face avant, et une fente centrale ouverte seulement en son milieu, placées comme sur la photo.
- **Profil** : droit sur le tibia, puis pli d'environ 45° au-dessus du creux en U, vers le cou-de-pied (profil rouge du schéma Decathlon).
- Épaisseur 2 mm. Les logos et marquages de l'original ne sont pas reproduits.

## Fichiers

| Fichiers | Pointure Salomon (mondopoint) | Largeur × hauteur (à plat) |
|---|---|---|
| `rigidificateur_salomon_S_gauche.stl` / `_droite.stl` | 24 – 26 (EU 38 – 41) | 106 × 180 mm |
| `rigidificateur_salomon_M_gauche.stl` / `_droite.stl` | 26,5 – 28,5 (EU 41,5 – 44,5) | 115 × 196 mm |
| `rigidificateur_salomon_L_gauche.stl` / `_droite.stl` | 29 – 31 (EU 45 – 48) | 123 × 209 mm |
| `rigidificateur_salomon_S_plat_*.stl` | S à plat, à former à chaud (recommandé) | 106 × 180 mm |
| `rigidificateur_salomon_M_plat_*.stl` | M à plat, à former à chaud (recommandé) | 115 × 196 mm |
| `rigidificateur_salomon_L_plat_*.stl` | L à plat, à former à chaud (recommandé) | 123 × 209 mm |

**Échelle** : la photo donne la forme exacte, mais pas la taille réelle. J'ai fixé la taille M à 115 mm de large. Si tu connais une dimension réelle du modèle Decathlon (largeur ou hauteur), ou celle de ta languette, ajuste avec `--echelle-largeur` et `--echelle-hauteur`. Tu peux aussi imprimer une version de test très fine (`--ep 0.6`) pour vérifier qu'elle rentre.

**Pose sur Salomon** : les boots Salomon n'ont pas la poche des boots Decathlon. Glisse la plaque entre la languette du chausson et la languette de la coque, rainures côté coque. Le serrage la maintient. Si elle bouge au chaussage, ajoute un velcro adhésif sur le chausson.

## Impression

- **Matière** : PETG, le plus simple à imprimer et à former à chaud. Le PP ou le nylon/PA tiennent mieux le froid, mais ils sont plus difficiles à imprimer et à former. **Pas de PLA** : il devient cassant au froid.
- **Recommandé : à plat puis formage à chaud** (fichiers `_plat`), en PETG.
  - **Pourquoi** : les couches restent dans le plan de la plaque, donc le pli est solide. Une pièce imprimée déjà pliée aurait un pli fait de couches en escalier, qui risque de se fendre au froid. Formée dans ta boot, la plaque prend aussi la forme exacte de ta languette.
  - **Comment** :
    1. Imprimer à plat, remplissage 100 %.
    2. Tremper 30 à 60 s dans de l'eau à 90 – 95 °C.
    3. Avec des gants, glisser tout de suite la plaque entre la languette du chausson et celle de la coque, la taille étroite au niveau du pli de la cheville.
    4. Chausser (chaussette épaisse), serrer et rester fléchi vers l'avant 2 à 3 min, le temps qu'elle refroidisse.
    5. Recommencer si besoin : le PETG se reforme autant de fois que tu veux.
- **Version pré-pliée** (fichiers sans `_plat`) : partie haute à plat sur le plateau, jambes à 45°. Elle est moins solide au niveau du pli.
- Raideur : `--ep 1.6` = plus souple, `--ep 2.5` = plus raide.

## Régénérer

```bash
pip install numpy trimesh manifold3d
python3 generate_rigidificateur.py --taille M                     # gauche + droite, pliées
python3 generate_rigidificateur.py --taille M --pli 0             # à plat
python3 generate_rigidificateur.py --taille M --pli 55 --hauteur-pli 65
python3 generate_rigidificateur.py --taille M --echelle-largeur 0.95 --echelle-hauteur 1.05
```
