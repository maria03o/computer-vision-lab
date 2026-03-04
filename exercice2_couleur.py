"""
 Manipulation d'images en couleur + conversion en niveaux de gris
"""

import cv2
import numpy as np
import os

IMAGE_PATH = "assets/sample.jpg"
OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_color(path: str) -> np.ndarray:
    """Charge une image couleur BGR et vérifie le chargement."""
    img = cv2.imread(path, cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError(f"Impossible de charger l'image : '{path}'")
    print(f" Image couleur chargée — shape : {img.shape}, dtype : {img.dtype}")
    return img


def invert_color(img: np.ndarray) -> np.ndarray:
    """Inverse chaque canal R, G, B indépendamment (255 - valeur)."""
    return (255 - img.astype(np.int16)).clip(0, 255).astype(np.uint8)


def color_to_gray_manual(img_bgr: np.ndarray) -> np.ndarray:
    """
    Conversion couleur → niveaux de gris SANS cv2.cvtColor.
    Formule ITU-R BT.601 :
        Gray = 0.299·R + 0.587·G + 0.114·B
    Note : OpenCV stocke en BGR, donc img[:,:,0]=B, [1]=G, [2]=R
    """
    b = img_bgr[:, :, 0].astype(np.float32)
    g = img_bgr[:, :, 1].astype(np.float32)
    r = img_bgr[:, :, 2].astype(np.float32)
    gray = (0.114 * b + 0.587 * g + 0.299 * r).clip(0, 255).astype(np.uint8)
    return gray


def split_channels(img_bgr: np.ndarray) -> dict:
    """Sépare et retourne les 3 canaux BGR individuellement."""
    b, g, r = cv2.split(img_bgr)
    # Reconstruire chaque canal en image BGR pour l'affichage coloré
    zeros = np.zeros_like(b)
    return {
        "Blue  channel": cv2.merge([b, zeros, zeros]),
        "Green channel": cv2.merge([zeros, g, zeros]),
        "Red   channel": cv2.merge([zeros, zeros, r]),
    }


def show_dtype_color(img: np.ndarray) -> None:
    """Affiche l'image couleur après conversion en différents types."""
    dtypes = {"uint8": np.uint8, "uint32": np.uint32,
              "float32": np.float32, "float64": np.float64}
    for label, dtype in dtypes.items():
        conv = img.astype(dtype)
        print(f"  dtype={label:10s} | shape={conv.shape} | max={conv.max():.1f}")
        disp = conv / 255.0 if dtype in (np.float32, np.float64) else conv
        cv2.imshow(f"dtype = {label}", disp)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def main():
    # 1. Chargement couleur
    img = load_color(IMAGE_PATH)

    # 2. Inversion couleur
    img_inv = invert_color(img)
    cv2.imshow("Couleur originale  |  Inversée",
               np.hstack([img, img_inv]))
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    # 3. Conversion en niveaux de gris
    #    a) Méthode manuelle (formule ITU-R)
    gray_manual = color_to_gray_manual(img)
    #    b) Méthode OpenCV (référence)
    gray_cv2    = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    diff = cv2.absdiff(gray_manual, gray_cv2)
    print(f"[Info] Différence max manuel vs cv2 : {diff.max()} pixels")

    cv2.imshow("Gris manuel  |  Gris cv2",
               np.hstack([gray_manual, gray_cv2]))
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    # 4. Visualisation des canaux séparés
    channels = split_channels(img)
    row = np.hstack(list(channels.values()))
    cv2.imshow("Canaux B | G | R", row)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    # 5. Effets des types
    print("\n── Effets des conversions de type (couleur) ──")
    show_dtype_color(img)

    # 6. Sauvegarde
    cv2.imwrite(os.path.join(OUTPUT_DIR, "ex2_inverse_couleur.png"), img_inv)
    cv2.imwrite(os.path.join(OUTPUT_DIR, "ex2_gris_manuel.png"),    gray_manual)
    cv2.imwrite(os.path.join(OUTPUT_DIR, "ex2_gris_cv2.png"),       gray_cv2)
    print(" Images sauvegardées dans outputs/")


if __name__ == "__main__":
    main()