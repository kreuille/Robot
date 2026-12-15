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
| `rigidificateur_salomon_M_plat_*.stl` | M sans pli, à former à chaud | 115 × 196 mm |

**Échelle** : la photo donne la forme exacte, mais pas la taille réelle. J'ai fixé la taille M à 115 mm de large. Si tu connais une dimension réelle du modèle Decathlon (largeur ou hauteur), ou celle de ta languette, ajuste avec `--echelle-largeur` et `--echelle-hauteur`. Tu peux aussi imprimer une version de test très fine (`--ep 0.6`) pour vérifier qu'elle rentre.

**Pose sur Salomon** : les boots Salomon n'ont pas la poche des boots Decathlon. Glisse la plaque entre la languette du chausson et la languette de la coque, rainures côté coque. Le serrage la maintient. Si elle bouge au chaussage, ajoute un velcro adhésif sur le chausson.

## Impression

- **Matière** : PP ou nylon/PA (au plus près de l'original et le mieux au froid), sinon PETG. **Pas de PLA** : il devient cassant au froid.
- **Version pliée** : partie haute à plat sur le plateau, face chausson dessous. Les jambes montent à 45° : en général, ça passe sans support. Remplissage 100 % (ou 4 à 5 périmètres).
- **Version plate + formage** : imprimer `_plat` à plat. Chauffer au décapeur juste au-dessus du creux en U (PETG vers 80 °C), puis plier à ~45° sur un tube de Ø 60 mm, ou directement sur la languette.
- Raideur : `--ep 1.6` = plus souple, `--ep 2.5` = plus raide.

## Régénérer

```bash
pip install numpy trimesh manifold3d
python3 generate_rigidificateur.py --taille M                     # gauche + droite, pliées
python3 generate_rigidificateur.py --taille M --pli 0             # à plat
python3 generate_rigidificateur.py --taille M --pli 55 --hauteur-pli 65
python3 generate_rigidificateur.py --taille M --echelle-largeur 0.95 --echelle-hauteur 1.05
```
