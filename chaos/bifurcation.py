"""Diagramme de bifurcation (« diagramme de Feigenbaum »).

Pour chaque valeur de μ, on itère u_{n+1} = f(μ, u_n) assez longtemps pour oublier la
condition initiale (régime transitoire), puis on relève les termes suivants : ce sont
(approximativement) les valeurs d'adhérence de la suite, c'est-à-dire l'attracteur
(point fixe, cycle ou bande chaotique).

Le code d'origine traçait des millions de points avec ``plt.scatter`` puis sauvegardait
à 1 200-2 000 dpi, d'où des images de plus de 40 Mo. Ici on calcule directement une
image : chaque colonne correspond à une valeur de μ et chaque pixel compte combien de
termes de la suite sont tombés dans la case correspondante de [0, 1]. Toutes les valeurs
de μ sont itérées en même temps grâce à numpy.
"""

from __future__ import annotations

import numpy as np

from .applications import Application


def densite_bifurcation(
    app: Application,
    mu_min: float,
    mu_max: float,
    *,
    n_mu: int = 2000,
    n_cases: int = 1000,
    n_transitoire: int = 1000,
    n_points: int = 1000,
    x0: float | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Calcule le diagramme de bifurcation de ``app`` pour μ ∈ [mu_min, mu_max].

    Renvoie ``(mus, H)`` où ``mus`` contient les ``n_mu`` valeurs de μ et où
    ``H[i, j]`` est le nombre de termes u_n (parmi les ``n_points`` relevés après
    ``n_transitoire`` itérations) qui tombent dans la i-ième des ``n_cases`` cases de
    [0, 1] pour μ = mus[j].
    """
    if not 0 <= mu_min <= mu_max <= app.mu_max:
        raise ValueError(f"il faut 0 ≤ mu_min ≤ mu_max ≤ {app.mu_max:g} pour l'application {app.nom}")

    mus = np.linspace(mu_min, mu_max, n_mu)
    x = np.full(n_mu, app.x_critique if x0 is None else float(x0))
    for _ in range(n_transitoire):
        x = app(mus, x)

    colonnes = np.arange(n_mu)
    indices = np.empty((n_points, n_mu), dtype=np.int64)
    for k in range(n_points):
        x = app(mus, x)
        lignes = np.clip((x * n_cases).astype(np.int64), 0, n_cases - 1)
        indices[k] = lignes * n_mu + colonnes
    H = np.bincount(indices.ravel(), minlength=n_cases * n_mu).reshape(n_cases, n_mu)
    return mus, H


def trace_bifurcation(ax, app: Application, mu_min: float, mu_max: float, *, seuil: float = 0.01, **options):
    """Trace le diagramme de bifurcation dans les axes matplotlib ``ax``.

    Une case est noire dès qu'elle reçoit une fraction ``seuil`` des termes (cycles
    attractifs) ; en dessous, le gris est d'autant plus clair que la case est peu
    visitée, ce qui fait apparaître la structure des bandes chaotiques. Les ``options``
    sont transmises à :func:`densite_bifurcation`.
    """
    mus, H = densite_bifurcation(app, mu_min, mu_max, **options)
    n_points = H[:, 0].sum()
    intensite = np.sqrt(np.minimum(H / (seuil * n_points), 1.0))
    ax.imshow(
        intensite,
        origin="lower",
        aspect="auto",
        cmap="gray_r",
        vmin=0,
        vmax=1,
        extent=(mu_min, mu_max, 0, 1),
    )
    ax.set_xlim(mu_min, mu_max)
    ax.set_ylim(0, 1)
    ax.set_xlabel(r"$\mu$")
    ax.set_ylabel(r"$u_n$")
    return mus, H
