"""Régénère les figures du TIPE.

    python -m chaos                       # toutes les figures, dans figures/
    python -m chaos markus_lyapunov_AB    # une seule figure
    python -m chaos --rapide              # aperçu basse résolution (quelques secondes)
    python -m chaos --liste               # liste des figures disponibles
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # pas de fenêtre : on écrit directement les fichiers

import matplotlib.pyplot as plt  # noqa: E402

from .figures import FIGURES  # noqa: E402

DOSSIER_FIGURES = Path(__file__).resolve().parent.parent / "figures"


def main(argv: list[str] | None = None) -> int:
    # Sous Windows, une sortie redirigée est en cp1252, qui ne connaît pas « μ ».
    sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(
        prog="python -m chaos",
        description="Régénère les figures du TIPE « Suite logistique et chaos déterministe ».",
    )
    parser.add_argument("noms", nargs="*", metavar="figure", help="figures à générer (par défaut : toutes)")
    parser.add_argument("--liste", action="store_true", help="affiche les figures disponibles et quitte")
    parser.add_argument("--rapide", action="store_true", help="basse résolution, pour tester en quelques secondes")
    parser.add_argument("--dossier", type=Path, default=DOSSIER_FIGURES, help="dossier de sortie (défaut : figures/)")
    parser.add_argument("--dpi", type=int, default=150, help="résolution des PNG (défaut : 150)")
    args = parser.parse_args(argv)

    if args.liste:
        for nom, fonction in FIGURES.items():
            print(f"{nom:24s} {fonction.__doc__.strip()}")
        return 0

    inconnues = sorted(set(args.noms) - FIGURES.keys())
    if inconnues:
        parser.error(f"figure inconnue : {', '.join(inconnues)} (voir --liste)")

    args.dossier.mkdir(parents=True, exist_ok=True)
    for nom in args.noms or FIGURES:
        debut = time.perf_counter()
        figure = FIGURES[nom](rapide=args.rapide)
        chemin = args.dossier / f"{nom}.png"
        figure.savefig(chemin, dpi=args.dpi)
        plt.close(figure)
        print(f"{chemin}  ({time.perf_counter() - debut:.1f} s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
