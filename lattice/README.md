# Pièce lattice 30 × 30 × 10 mm

Treillis de barres reconstitué d'après les photos de la pièce jaune :

- grille carrée de barres en haut et en bas (3 × 3 cadres) ;
- grille décalée d'une demi-cellule au milieu de l'épaisseur (vue de dessus : 4 trous par cadre) ;
- barres diagonales reliant chaque nœud haut/bas aux nœuds du milieu (vue de côté : losanges) ;
- nœuds arrondis (union lisse).

Fichiers :

- `lattice_30x30x10.stl` : fichier à imprimer (STL binaire, étanche, un seul corps, ~3,7 cm³)
- `generate_struts.py` : générateur paramétrable
- `generate_schwarz_p.py` : première version (surface TPMS Schwarz-P), gardée comme variante
- `apercu.png` : rendu

```bash
pip install numpy scikit-image trimesh
python3 generate_struts.py                    # valeurs par défaut (barres Ø2,4 mm, diagonales Ø2 mm)
python3 generate_struts.py --r 1.5 --rd 1.3   # barres plus épaisses
python3 generate_struts.py --n 4              # 4 x 4 cellules
```
