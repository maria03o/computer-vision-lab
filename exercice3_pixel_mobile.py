"""
 Déplacement d'un pixel noir avec le clavier
Touches :
  4 → Gauche   6 → Droite   8 → Haut   2 → Bas   0 → Quitter
"""

import cv2
import numpy as np
import os
from random import randrange

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

HEIGHT_IMG = 200
WIDTH_IMG  = 400
STEP       = 5
SQUARE_R   = 2

KEY_LEFT  = ord('4')
KEY_RIGHT = ord('6')
KEY_UP    = ord('8')
KEY_DOWN  = ord('2')
KEY_QUIT  = ord('0')


def find_black_pixel(img: np.ndarray):
    """Q1 — Retourne (y, x) du premier pixel noir dans l'image."""
    positions = np.argwhere(img == 0)
    if len(positions) == 0:
        raise ValueError("Aucun pixel noir trouvé dans l'image.")
    y, x = positions[0]
    return int(y), int(x)


def create_img_with_point_rand(h: int, w: int) -> np.ndarray:
    """Crée une image blanche float32 avec un unique pixel noir aléatoire."""
    img = np.ones((h, w), dtype=np.float32)
    img[randrange(h), randrange(w)] = 0
    return img


def draw_square(img: np.ndarray, y: int, x: int) -> np.ndarray:
    """Q3 — Carré 5×5 centré sur (y,x) SANS boucle (slicing NumPy)."""
    canvas = img.copy()
    y1 = max(0, y - SQUARE_R)
    y2 = min(img.shape[0], y + SQUARE_R + 1)
    x1 = max(0, x - SQUARE_R)
    x2 = min(img.shape[1], x + SQUARE_R + 1)
    canvas[y1:y2, x1:x2] = 0
    return canvas


def demo_morphology(y: int, x: int) -> None:
    """Q5 — Formes via érosion morphologique (cercle, ellipse, croix, rect)."""
    shapes = {
        "Cercle":    cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)),
        "Ellipse":   cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 15)),
        "Croix":     cv2.getStructuringElement(cv2.MORPH_CROSS,   (21, 21)),
        "Rectangle": cv2.getStructuringElement(cv2.MORPH_RECT,    (21, 21)),
    }
    base = np.ones((HEIGHT_IMG, WIDTH_IMG), dtype=np.uint8) * 255
    base[y, x] = 0

    panels = []
    for name, se in shapes.items():
        result  = cv2.erode(base, se)
        labeled = cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)
        cv2.putText(labeled, name, (5, 20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 120, 220), 1)
        panels.append(labeled)

    cv2.imshow("Q5 — Formes morphologiques", np.hstack(panels))
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def main():
    print(__doc__)

    # Créer l'image de départ
    img      = create_img_with_point_rand(HEIGHT_IMG, WIDTH_IMG)
    img_u8   = (img * 255).astype(np.uint8)

    # Q1 — trouver le pixel noir
    py, px = find_black_pixel(img)
    print(f"[Q1] Pixel noir trouvé en (y={py}, x={px})")

    # Q2 — boucle de déplacement
    while True:
        display = draw_square(img_u8, py, px)
        info    = cv2.cvtColor(display, cv2.COLOR_GRAY2BGR)
        cv2.putText(info,
                    f"Pos:({px},{py})  4=G 6=D 8=H 2=B 0=Quit",
                    (5, HEIGHT_IMG - 8),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.42, (0, 100, 220), 1)
        cv2.imshow("Exercice 3 — Deplacement pixel", info)

        key = cv2.waitKey(0) & 0xFF

        if   key == KEY_QUIT:  break
        elif key == KEY_LEFT:  px = max(SQUARE_R, px - STEP)
        elif key == KEY_RIGHT: px = min(WIDTH_IMG  - SQUARE_R - 1, px + STEP)
        elif key == KEY_UP:    py = max(SQUARE_R, py - STEP)
        elif key == KEY_DOWN:  py = min(HEIGHT_IMG - SQUARE_R - 1, py + STEP)

    cv2.destroyAllWindows()

    # Q4 — sauvegarder SANS compression (PNG lossless + BMP)
    final    = draw_square(img_u8, py, px)
    path_png = os.path.join(OUTPUT_DIR, "ex3_final.png")
    path_bmp = os.path.join(OUTPUT_DIR, "ex3_final.bmp")
    cv2.imwrite(path_png, final)
    cv2.imwrite(path_bmp, final)
    print(f"\n[Q4] Sauvegarde sans perte :\n  {path_png}\n  {path_bmp}")

    # Q5 — démonstration morphologique
    print("\n[Q5] Affichage des formes morphologiques...")
    demo_morphology(py, px)


if __name__ == "__main__":
    main()