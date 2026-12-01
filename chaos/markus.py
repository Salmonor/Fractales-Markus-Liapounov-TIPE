"""Fractales de Markus-Lyapunov.

On fixe un motif périodique de lettres A et B (par exemple « AB » ou « BBBBBBAAAAAA »)
et deux paramètres a et b. La suite étudiée est

    u_{k+1} = r_k · u_k (1 - u_k),  avec r_k = a ou b selon la k-ième lettre du motif.

Chaque point (b, a) du plan est colorié selon l'exposant de Lyapunov de cette suite,
avec les couleurs des images de Wikipédia (« Lyapunov fractal ») : jaune pour λ < 0
(stabilité), de plus en plus sombre jusqu'au noir quand λ → -∞, et bleu pour λ > 0
(chaos), du noir en λ = 0 au bleu vif. Les deux zones sont donc séparées par un liseré
sombre, là où λ s'annule.

Deux remarques utiles pour lire les images :

- sur la diagonale a = b, on retrouve l'exposant de Lyapunov de la suite logistique ;
- les motifs AB et BA donnent la même image (l'exposant ne change pas quand on décale
  le motif), sauf là où plusieurs attracteurs coexistent : le point de départ fait
  alors tomber la suite sur l'un ou sur l'autre.
"""

from __future__ import annotations

import numpy as np

from .applications import LOGISTIQUE, Application
from .lyapunov import exposant_lyapunov

# Couleurs (λ, (R, G, B)) mesurées sur l'image « Lyapunov-fractal-AB.png » de Wikipédia,
# en comparant ses pixels à l'exposant calculé aux mêmes points. L'échelle de λ est fixe :
# deux images se comparent directement.
_JAUNE = [  # λ < 0 : stabilité
    (-3.0, (0, 0, 0)),
    (-2.5, (29, 15, 0)),
    (-1.75, (71, 38, 0)),
    (-1.25, (109, 62, 0)),
    (-0.875, (138, 82, 0)),
    (-0.625, (162, 101, 0)),
    (-0.4, (186, 122, 0)),
    (-0.25, (204, 141, 0)),
    (-0.15, (218, 159, 0)),
    (-0.075, (231, 178, 0)),
    (-0.035, (240, 193, 0)),
    (0.0, (250, 215, 0)),
]
_BLEU = [  # λ ≥ 0 : chaos
    (0.0, (0, 0, 0)),
    (0.075, (0, 0, 40)),
    (0.15, (0, 0, 99)),
    (0.25, (0, 0, 154)),
    (0.4, (0, 0, 235)),
    (0.5, (0, 0, 255)),
]


def _degrade(L: np.ndarray, points) -> np.ndarray:
    """Interpole linéairement les couleurs ``points`` en fonction de λ (bornes saturées)."""
    lambdas = [lam for lam, _ in points]
    return np.stack([np.interp(L, lambdas, [rgb[k] for _, rgb in points]) for k in range(3)], axis=-1)


def couleurs(L: np.ndarray) -> np.ndarray:
    """Image RGB (valeurs entre 0 et 1) associée au tableau d'exposants ``L``."""
    rgb = np.where((L < 0)[..., np.newaxis], _degrade(L, _JAUNE), _degrade(L, _BLEU))
    return rgb / 255


def fractale(
    motif: str,
    a_lim: tuple[float, float],
    b_lim: tuple[float, float],
    *,
    resolution: int | tuple[int, int] = 800,
    app: Application = LOGISTIQUE,
    n_transitoire: int = 100,
    n_iterations: int = 400,
    x0: float | None = None,
) -> np.ndarray:
    """Exposant de Lyapunov λ(a, b) sur le pavé ``a_lim`` × ``b_lim``.

    ``resolution`` vaut n (image n × n) ou (largeur, hauteur). Le tableau renvoyé a la
    forme (hauteur, largeur) : la ligne i correspond à la i-ième valeur de a (axe
    vertical) et la colonne j à la j-ième valeur de b (axe horizontal).
    ``n_transitoire`` et ``n_iterations`` comptent des répétitions du motif.
    """
    motif = motif.upper()
    if not motif or set(motif) - {"A", "B"}:
        raise ValueError(f"motif invalide : {motif!r} (lettres A et B uniquement)")
    largeur, hauteur = (resolution, resolution) if isinstance(resolution, int) else resolution

    a = np.linspace(*a_lim, hauteur)[:, np.newaxis]
    b = np.linspace(*b_lim, largeur)[np.newaxis, :]
    a, b = np.broadcast_arrays(a, b)
    parametres = [a if lettre == "A" else b for lettre in motif]
    return exposant_lyapunov(app, parametres, x0=x0, n_transitoire=n_transitoire, n_iterations=n_iterations)


def trace_fractale(ax, L: np.ndarray, a_lim: tuple[float, float], b_lim: tuple[float, float]):
    """Affiche le tableau ``L`` calculé par :func:`fractale` avec les couleurs de Wikipédia."""
    etendue = (b_lim[0], b_lim[1], a_lim[0], a_lim[1])
    ax.imshow(couleurs(L), origin="lower", extent=etendue, aspect="auto", interpolation="nearest")
    ax.set_xlabel("$b$")
    ax.set_ylabel("$a$")
