# Pièce lattice 30 × 30 × 10 mm

Structure alvéolaire TPMS **Schwarz-P** (coque), cellule de 10 mm, 3 × 3 cellules,
reconstituée d'après les photos de la pièce jaune.

- `lattice_30x30x10.stl` : fichier à imprimer (STL binaire, étanche, un seul corps, ~1,8 cm³)
- `generate_lattice.py` : script de génération (paramétrable)
- `apercu.png` : rendu

```bash
pip install numpy scikit-image trimesh
python3 generate_lattice.py                      # valeurs par défaut
python3 generate_lattice.py --thickness 0.5      # parois plus épaisses
python3 generate_lattice.py --cell 7.5           # cellules plus petites (4 x 4)
python3 generate_lattice.py --zphase 0.75        # pièce retournée (cases en bas)
```
