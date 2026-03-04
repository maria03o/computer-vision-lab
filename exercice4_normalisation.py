"""
Normalisation d'image (étirement d'histogramme)
─────────────────────────────────────────────────────────────
Formule :
    PixelNormalisé = (Pixel - NiveauGris_min) × 255
                     ─────────────────────────────
                     NiveauGris_max - NiveauGris_min
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
from random import randrange

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def create_img_with_point_rand(h: int, w: int) -> np.ndarray:
    """Image blanche float32 avec un pixel noir aléatoire (code énoncé)."""
    img = np.ones((h, w), dtype=np.float32)
    img[randrange(h), randrange(w)] = 0
    return img


def create_dark_image(h: int = 200, w: int = 400) -> np.ndarray:
    """Crée une image intentionnellement sombre pour tester la normalisation."""
    img = np.random.randint(20, 100, (h, w), dtype=np.uint8)
    for i in range(h):
        img[i, :] = np.clip(img[i, :] + i // 5, 0, 100)
    return img


def normalize_image(img: np.ndarray) -> np.ndarray:
    """
    Normalise une image entre 0 et 255 selon la formule de l'énoncé :
        PixelNormalisé = (Pixel - min) × 255 / (max - min)
    """
    img_float = img.astype(np.float64)
    min_val   = img_float.min()
    max_val   = img_float.max()

    print(f"  NiveauGris_min   = {min_val:.1f}")
    print(f"  NiveauGris_max   = {max_val:.1f}")
    print(f"  Plage dynamique  = {max_val - min_val:.1f}")

    if max_val == min_val:
        print("  [Avertissement] Image uniforme — impossible de normaliser.")
        return np.zeros_like(img, dtype=np.uint8)

    normalized = (img_float - min_val) * 255.0 / (max_val - min_val)
    return normalized.clip(0, 255).astype(np.uint8)


def normalize_cv2(img: np.ndarray) -> np.ndarray:
    """Normalisation via cv2.normalize (pour comparaison)."""
    result = np.zeros_like(img)
    cv2.normalize(img, result, 0, 255, cv2.NORM_MINMAX)
    return result.astype(np.uint8)


def plot_histograms(img_orig: np.ndarray,
                    img_norm: np.ndarray,
                    title: str = "Normalisation") -> None:
    """Affiche et sauvegarde les histogrammes avant/après normalisation."""
    fig, axes = plt.subplots(2, 2, figsize=(12, 7))
    fig.suptitle(title, fontsize=14, fontweight="bold")
    fig.patch.set_facecolor("#f5f7fa")

    axes[0, 0].imshow(img_orig, cmap="gray", vmin=0, vmax=255)
    axes[0, 0].set_title("Image originale (sombre)", fontweight="bold")
    axes[0, 0].axis("off")

    axes[0, 1].imshow(img_norm, cmap="gray", vmin=0, vmax=255)
    axes[0, 1].set_title("Image normalisée", fontweight="bold")
    axes[0, 1].axis("off")

    axes[1, 0].hist(img_orig.ravel(), bins=256, range=(0, 256),
                    color="#1565c0", alpha=0.8)
    axes[1, 0].set_title("Histogramme — Original")
    axes[1, 0].set_xlabel("Niveau de gris")
    axes[1, 0].set_ylabel("Fréquence")
    axes[1, 0].set_xlim([0, 255])
    axes[1, 0].axvline(img_orig.min(), color="red",   linestyle="--",
                       label=f"min={img_orig.min()}")
    axes[1, 0].axvline(img_orig.max(), color="green", linestyle="--",
                       label=f"max={img_orig.max()}")
    axes[1, 0].legend(fontsize=8)

    axes[1, 1].hist(img_norm.ravel(), bins=256, range=(0, 256),
                    color="#00838f", alpha=0.8)
    axes[1, 1].set_title("Histogramme — Normalisé")
    axes[1, 1].set_xlabel("Niveau de gris")
    axes[1, 1].set_ylabel("Fréquence")
    axes[1, 1].set_xlim([0, 255])
    axes[1, 1].axvline(0,   color="red",   linestyle="--", label="min=0")
    axes[1, 1].axvline(255, color="green", linestyle="--", label="max=255")
    axes[1, 1].legend(fontsize=8)

    for ax in axes.ravel():
        ax.set_facecolor("#fafbfc")

    plt.tight_layout()
    save_path = os.path.join(OUTPUT_DIR, "ex4_histogrammes.png")
    plt.savefig(save_path, dpi=120, bbox_inches="tight")
    print(f" Histogrammes sauvegardés : {save_path}")
    plt.show()


def main():
    print(__doc__)

    HEIGHT, WIDTH = 200, 400

    # ── Cas 1 : image de l'énoncé ─────────────────────────────────────────────
    print("── Cas 1 : image avec pixel aléatoire (code énoncé) ──")
    img_rand    = create_img_with_point_rand(HEIGHT, WIDTH)
    cv2.imshow("image gray (enonce)", img_rand)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    img_rand_u8   = (img_rand * 255).astype(np.uint8)
    img_rand_norm = normalize_image(img_rand_u8)
    print()

    # ── Cas 2 : image sombre synthétique ──────────────────────────────────────
    print("── Cas 2 : image sombre synthetique ──")
    img_dark = create_dark_image(HEIGHT, WIDTH)
    print(f"  Image sombre — min={img_dark.min()}, max={img_dark.max()}")

    img_norm_manual = normalize_image(img_dark)
    img_norm_cv2    = normalize_cv2(img_dark)

    diff = cv2.absdiff(img_norm_manual, img_norm_cv2)
    print(f"  Difference max manuel vs cv2 : {diff.max()} pixel(s)")

    cv2.imshow("Sombre  |  Normalise (manuel)",
               np.hstack([img_dark, img_norm_manual]))
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    plot_histograms(img_dark, img_norm_manual,
                    "Etirement d'histogramme — Image sombre synthetique")

    cv2.imwrite(os.path.join(OUTPUT_DIR, "ex4_sombre.png"),    img_dark)
    cv2.imwrite(os.path.join(OUTPUT_DIR, "ex4_normalise.png"), img_norm_manual)
    print(f" Images sauvegardees dans {OUTPUT_DIR}/")

    # ── Cas 3 : image réelle (optionnel) ──────────────────────────────────────
    real_path = "assets/sample.jpg"
    img_real  = cv2.imread(real_path, cv2.IMREAD_GRAYSCALE)
    if img_real is not None:
        print(f"\n── Cas 3 : image reelle ({real_path}) ──")
        img_real_norm = normalize_image(img_real)
        cv2.imshow("Reelle : Original  |  Normalise",
                   np.hstack([img_real, img_real_norm]))
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        cv2.imwrite(os.path.join(OUTPUT_DIR, "ex4_reel_normalise.png"), img_real_norm)
        plot_histograms(img_real, img_real_norm,
                        "Normalisation — Image reelle")
    else:
        print(f"\n[Info] Image reelle non trouvee ({real_path}), cas 3 ignore.")


if __name__ == "__main__":
    main()