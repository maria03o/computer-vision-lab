
"""
Manipulation d'images en niveaux de gris

"""

import cv2
import numpy as np
import os

IMAGE_PATH = "assets/sample.jpg"
OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_grayscale(path: str) -> np.ndarray:
    img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise FileNotFoundError(
            f"Impossible de charger l'image : '{path}'\n"
            "Vérifiez que assets/sample.jpg existe."
        )
    print(f" Image chargée — taille : {img.shape}, dtype : {img.dtype}")
    return img


def invert_vectorized(img: np.ndarray) -> np.ndarray:
    return (255 - img.astype(np.int16)).clip(0, 255).astype(np.uint8)


def show_dtype_effects(img: np.ndarray) -> None:
    dtypes = {
        "uint8  (original)": np.uint8,
        "uint32":            np.uint32,
        "float32":           np.float32,
        "float64":           np.float64,
    }
    for label, dtype in dtypes.items():
        converted = img.astype(dtype)
        print(f"  dtype={label:22s} | min={converted.min():.1f} | max={converted.max():.1f}")
        display = converted / 255.0 if dtype in (np.float32, np.float64) else converted
        cv2.imshow(f"dtype = {label}", display)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def demo_slicing(img: np.ndarray) -> np.ndarray:
    img_copy = img.copy()
    h, w = img.shape
    roi = img_copy[0: h // 2, 0: w // 2]
    print(f"[Slicing] ROI shape : {roi.shape}")
    img_copy[0: h // 2, 0: w // 2] = 255 - roi
    return img_copy


def main():
    img = load_grayscale(IMAGE_PATH)
    img_resultat = invert_vectorized(img)

    cv2.imshow("Original  |  Inversée", np.hstack([img, img_resultat]))
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    out_path = os.path.join(OUTPUT_DIR, "ex1_inverse.png")
    cv2.imwrite(out_path, img_resultat)
    print(f" Image sauvegardée : {out_path}")

    print("\n── Effets des conversions de type ──")
    show_dtype_effects(img)

    img_sliced = demo_slicing(img)
    cv2.imshow("Slicing : ROI inversée", img_sliced)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print("\n── Valeurs de quelques pixels ──")
    for (y, x) in [(0, 0), (10, 10), (50, 50)]:
        print(f"  img[{y},{x}] = {img[y, x]:3d}  →  inversé = {img_resultat[y, x]:3d}")


if __name__ == "__main__":
    main()