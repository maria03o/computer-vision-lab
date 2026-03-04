"""
Vision par Ordinateur
Auteure : Maria Boukabous

Lanceur principal — exécute  de votre choix.
Usage : python main.py [1|2|3|4|all]
"""

import sys


def run_ex1():
    print("\n" + "═" * 60)
    print("   1 — Niveaux de gris")
    print("═" * 60)
    import exercice1_niveaux_gris as ex1
    ex1.main()


def run_ex2():
    print("\n" + "═" * 60)
    print("   2 — Image couleur")
    print("═" * 60)
    import exercice2_couleur as ex2
    ex2.main()


def run_ex3():
    print("\n" + "═" * 60)
    print("  3 — Pixel mobile (Examen 2021-2022)")
    print("═" * 60)
    import exercice3_pixel_mobile as ex3
    ex3.main()


def run_ex4():
    print("\n" + "═" * 60)
    print("   4 — Normalisation d'image")
    print("═" * 60)
    import exercice4_normalisation as ex4
    ex4.main()


MENU = {
    "1": ("1 — Niveaux de gris",           run_ex1),
    "2": ("2 — Image couleur",              run_ex2),
    "3": ("3 — Pixel mobile (Examen)",      run_ex3),
    "4": ("4 — Normalisation d'image",      run_ex4),
}


def main():
    # Si argument en ligne de commande
    if len(sys.argv) > 1:
        choice = sys.argv[1].lower()
        if choice == "all":
            for key in sorted(MENU):
                MENU[key][1]()
            return
        if choice in MENU:
            MENU[choice][1]()
            return
        print(f"[Erreur] Argument invalide : '{choice}'")
        print("Usage : python main.py [1|2|3|4|all]")
        sys.exit(1)

    # Menu interactif
    print("\n" + "╔" + "═" * 52 + "╗")
    print("║    Vision par Ordinateur             ║")
    print("╠" + "═" * 52 + "╣")
    for key, (label, _) in MENU.items():
        print(f"║   [{key}]  {label:<42} ║")
    print("║   [q]  Quitter" + " " * 37 + "║")
    print("╚" + "═" * 52 + "╝")

    while True:
        choice = input("\nVotre choix : ").strip().lower()
        if choice == "q":
            print("Au revoir !")
            break
        if choice in MENU:
            MENU[choice][1]()
        else:
            print(f"  ⚠ Choix invalide : '{choice}' — entrez 1, 2, 3, 4 ou q.")


if __name__ == "__main__":
    main()