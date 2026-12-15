# Rigidificateur de languette en X pour boots de snowboard Salomon

Pièce reprise des photos du rigidificateur Decathlon (Dreamscape). Cette plaque fine se met dans la languette et rend la boot plus raide d'environ 2 points de flex (5/10 → 7/10) :

- **forme en X** : 2 ailes en haut sur le tibia, une taille étroite (~76 mm) au pli de la cheville, 2 jambes en bas sur le cou-de-pied ;
- **profil pré-plié** (comme le profil rouge du schéma Decathlon) : la partie haute est droite sur le tibia, puis un pli d'environ 45° (rayon 30 mm) au niveau de la cheville, et les jambes partent vers l'avant sur le cou-de-pied ;
- **2 mm d'épaisseur** : la taille étroite et la fente centrale (3 fentes traversantes) gardent un peu de jeu au pli ; les ailes et les jambes raidissent la flexion vers l'avant ;
- **2 rainures courbes** sur la face avant, comme sur l'original ;
- **pose sur Salomon** : les boots Salomon n'ont pas la poche des boots Decathlon. On glisse la plaque entre la languette du chausson et la languette de la coque, rainures côté coque. Le serrage (lacets, BOA ou Speed Lace) la tient. Un point de colle textile ou un velcro adhésif sur le chausson évite qu'elle bouge au chaussage.

La même pièce sert pour le pied gauche et le pied droit : en imprimer **2**.

| Fichier | Pointure Salomon (mondopoint) | Largeur × hauteur (à plat) |
|---|---|---|
| `rigidificateur_salomon_S.stl` | 24 – 26 (EU 38 – 41) | 106 × 181 mm |
| `rigidificateur_salomon_M.stl` | 26,5 – 28,5 (EU 41,5 – 44,5) | 115 × 197 mm |
| `rigidificateur_salomon_L.stl` | 29 – 31 (EU 45 – 48) | 123 × 211 mm |

`rigidificateur_salomon_M_plat.stl` est la même pièce M sans pli, à mettre en forme à chaud (voir plus bas).

Les dimensions sont estimées d'après les photos. Avant d'imprimer, mesure la languette de ta coque : largeur en haut, et hauteur entre le haut et le cou-de-pied. Ajuste ensuite avec `--echelle-largeur` et `--echelle-hauteur`. Tu peux aussi d'abord imprimer une version de test très fine (`--ep 0.6`) pour vérifier qu'elle rentre.

![aperçu](apercu.png)

## Impression

- **Matière** : PETG (minimum), PP ou nylon/PA (le mieux au froid, et c'est ce qui ressemble le plus à l'original). **Pas de PLA** : il devient cassant au froid.
- **Version pliée** : poser la partie haute (tibia) à plat sur le plateau, face chausson en dessous. Les jambes montent à 45° : ça s'imprime en général sans support (sinon, ajouter des supports arbres sous les jambes). Remplissage 100 % (ou 4 à 5 périmètres).
- **Version plate + formage** : imprimer `_plat` à plat, puis chauffer la zone de la taille au décapeur thermique (PETG vers 80 °C, jusqu'à ce qu'elle ramollisse). La plier à ~45° sur un tube de Ø 60 mm, ou directement sur la languette de la boot.
- Ébavurer les bords.
- Raideur : `--ep 1.6` = plus souple, `--ep 2.5` = plus raide.

## Régénérer

```bash
pip install numpy trimesh manifold3d
python3 generate_rigidificateur.py --taille M
python3 generate_rigidificateur.py --taille M --ep 2.4                    # plus raide
python3 generate_rigidificateur.py --taille M --pli 55 --hauteur-pli 90   # pli plus marqué, plus bas
python3 generate_rigidificateur.py --taille M --pli 0                     # à plat
python3 generate_rigidificateur.py --taille L --echelle-largeur 0.92      # languette plus étroite
```
