# Rigidificateur de languette pour boots de snowboard Salomon

Inspiré du **Flex Up** Dreamscape de Decathlon : une plaque glissée dans la languette, qui rend la boot plus raide d'environ 2 points de flex (5/10 → 7/10). Le modèle Decathlon tient dans une poche de la languette qui n'existe que sur les boots Decathlon. Cette version est donc adaptée aux Salomon :

- **pose** : entre le chausson et la languette de la coque (côté nervures vers la coque), ou sanglée sur la languette du chausson ;
- **fixation** : 2 paires de fentes pour une sangle velcro de 25 mm (en haut et sous la cheville) ;
- **forme** : droite dans la longueur, à peine arrondie dans la largeur (R 250 mm, soit ~3 mm de creux sur la largeur) pour suivre l'arrondi de la languette ; `--rt 0` pour une plaque totalement plate ;
- **raideur** : plaque de 2,6 mm et 3 nervures de 2 mm, arrêtées à 30 mm du bas pour garder de la souplesse au cou-de-pied ; ajours dans le bas.

| Fichier | Pointure Salomon (mondopoint) | Hauteur |
|---|---|---|
| `rigidificateur_salomon_S.stl` | 24 – 26 (EU 38 – 41) | 190 mm |
| `rigidificateur_salomon_M.stl` | 26,5 – 28,5 (EU 41,5 – 44,5) | 210 mm |
| `rigidificateur_salomon_L.stl` | 29 – 31 (EU 45 – 48) | 228 mm |

Les dimensions sont des estimations. Mesure la languette de ta boot (hauteur entre le cou-de-pied et le haut, largeur à la cheville), puis ajuste `TAILLES` dans le script.

## Impression

- **Matière** : PETG (minimum), PA/nylon ou PA-CF (le mieux au froid). **Pas de PLA** : il devient cassant au froid.
- Imprimer côté tibia sur le plateau (nervures vers le haut). Avec l'arrondi léger, peu ou pas de supports ; plaque plate (`--rt 0`) : aucun support. Remplissage 100 %, 4 périmètres ou plus.
- Poncer les bords des fentes pour ne pas abîmer la sangle.

## Régler

```bash
pip install numpy trimesh manifold3d
python3 generate_rigidificateur.py --taille M                    # défaut
python3 generate_rigidificateur.py --taille M --ep 3.2           # plus raide
python3 generate_rigidificateur.py --taille M --nervure 0        # plus souple, plus fin
python3 generate_rigidificateur.py --taille M --rt 0           # totalement plate
python3 generate_rigidificateur.py --taille L --sangle 20       # sangle de 20 mm
```
