#  computer-vision-lab

<div align="center">

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.8%2B-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-1.26%2B-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.8%2B-11557c?style=for-the-badge)

**USTHB FI 2024-2025 | M2 SII | Module : Vision par Ordinateur**

</div>

---

##  Structure du Projet

```
vision-tp1/
├── main.py                         # Lanceur interactif (menu)
├── exercice1_niveaux_gris.py       # Ex.1 — Manipulation image gris
├── exercice2_couleur.py            # Ex.2 — Image couleur + conversion
├── exercice3_pixel_mobile.py       # Ex.3 — Pixel mobile (Examen 2021-22)
├── exercice4_normalisation.py      # Ex.4 — Normalisation / étirement histo
├── requirements.txt
├── assets/                         # ← Placez votre image ici (sample.jpg)
└── outputs/                        # Images générées automatiquement
```

---

##  Installation & Lancement

```bash
# 1. Cloner / télécharger le projet
cd vision-tp1

# 2. Créer l'environnement virtuel
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS / Linux

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Ajouter une image de test
mkdir assets
# Copiez une image dans assets/sample.jpg

# 5. Lancer le menu interactif
python main.py

# Ou lancer un exercice directement
python main.py 1
python main.py 4
python main.py all
```

---

##  Contenu des Exercices

###  1 — Niveaux de gris
| Fonctionnalité | Fonction |
|---|---|
| Chargement avec vérification | `load_grayscale()` |
| Inversion `255 - pixel` | `invert_vectorized()` |
| Changement de type (uint32, float32, float64…) | `show_dtype_effects()` |
| Slicing NumPy | `demo_slicing()` |
| Sauvegarde `imwrite` | intégré dans `main()` |

###  2 — Image couleur
| Fonctionnalité | Fonction |
|---|---|
| Chargement couleur BGR | `load_color()` |
| Inversion couleur | `invert_color()` |
| Conversion gris manuelle (formule ITU-R BT.601) | `color_to_gray_manual()` |
| Séparation des canaux B, G, R | `split_channels()` |
| Comparaison avec `cv2.cvtColor` | intégré dans `main()` |

###  3 — Pixel Mobile *(Examen 2021-2022)*
| Question | Implémentation |
|---|---|
| Q1 — Position du pixel noir | `find_black_pixel()` via `np.argwhere` |
| Q2 — Déplacement clavier (4/6/8/2/0) | boucle `while` + `cv2.waitKey` |
| Q3 — Carré 5×5 **sans boucle** | slicing NumPy `img[y1:y2, x1:x2] = 0` |
| Q4 — Sauvegarde sans compression | PNG lossless + BMP |
| Q5 — Forme via filtre morphologique | `demo_morphology()` + explication détaillée |

**Touches :**
```
4 → Gauche    6 → Droite    8 → Haut    2 → Bas    0 → Quitter
```

###  4 — Normalisation d'image
**Formule implémentée :**
```
PixelNormalisé = (Pixel - NiveauGris_min) × 255
                 ─────────────────────────────
                 NiveauGris_max - NiveauGris_min
```

| Fonctionnalité | Détail |
|---|---|
| Normalisation manuelle | `normalize_image()` — formule de l'énoncé |
| Normalisation cv2 | `normalize_cv2()` — pour comparaison |
| Visualisation histogrammes | `plot_histograms()` — matplotlib |
| Image test synthétique sombre | `create_dark_image()` |
| Image réelle | `normalize_real_image()` |

---

##  Points clés retenus

**Q3 — Carré sans boucle** : le slicing NumPy `img[y-2:y+3, x-2:x+3] = 0` est **vectoriel** — pas de boucle Python, et c'est instantané même sur de grandes images.

**Q4 — Format sans perte** :
- `.png` → compression lossless (recommandé)
- `.bmp` → aucune compression, fichier plus lourd
- `.jpg` → **à éviter** (compression avec perte)

**Q5 — Morphologie** : la **dilatation** (ou **érosion** selon la convention fond/objet) avec un élément structurant `cv2.MORPH_ELLIPSE`, `cv2.MORPH_CROSS` ou `cv2.MORPH_RECT` permet de remplacer le carré par n'importe quelle forme géométrique.

---

