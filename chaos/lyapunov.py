r"""Exposant de Lyapunov.

Pour la suite u_{k+1} = f(r_k, u_k), l'exposant de Lyapunov est

    λ = lim (1/n) Σ_{k<n} ln |∂f/∂x (r_k, u_k)|.

Il mesure la vitesse moyenne (exponentielle) à laquelle deux trajectoires très proches
s'écartent l'une de l'autre :

- λ < 0 : les trajectoires se rapprochent, la suite converge vers un cycle attractif
  (λ → -∞ pour un cycle super-attractif, qui passe par le point critique) ;
- λ = 0 : point de bifurcation ;
- λ > 0 : sensibilité aux conditions initiales, c'est le chaos.

La suite des paramètres (r_k) peut être constante (suite logistique classique) ou
périodique, ce qui donne les fractales de Markus-Lyapunov (voir :mod:`chaos.markus`).
"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np

from .applications import Application

# Plancher pour |f'| : évite ln(0) = -inf quand l'orbite tombe pile sur le point
# critique (cycle super-attractif). On obtient alors un λ très négatif, ce qui est le
# bon comportement. Le code d'origine sautait ces termes, ce qui donnait λ ≈ 0.
_PLANCHER = np.finfo(float).tiny


def exposant_lyapunov(
    app: Application,
    parametres: Sequence,
    *,
    x0: float | None = None,
    n_transitoire: int = 1000,
    n_iterations: int = 1000,
) -> np.ndarray:
    """Exposant de Lyapunov de u_{k+1} = f(r_k, u_k), où (r_k) répète ``parametres``.

    ``parametres`` est une liste de nombres ou de tableaux de même forme, un par étape du
    motif : ``[mus]`` pour la suite classique, ``[a, b]`` pour le motif AB, etc. Le calcul
    est fait en parallèle sur toutes les cases des tableaux, et le résultat a leur forme.

    ``n_transitoire`` et ``n_iterations`` comptent des répétitions complètes du motif.
    """
    params = np.broadcast_arrays(*(np.asarray(p, dtype=float) for p in parametres))
    x = np.full(params[0].shape, app.x_critique if x0 is None else float(x0))

    for _ in range(n_transitoire):
        for r in params:
            x = app(r, x)

    somme = np.zeros(params[0].shape)
    for _ in range(n_iterations):
        for r in params:
            somme += np.log(np.maximum(np.abs(app.derivee(r, x)), _PLANCHER))
            x = app(r, x)
    return somme / (n_iterations * len(params))


def trace_lyapunov(ax, app: Application, mu_min: float, mu_max: float, *, n_mu: int = 2000, **options):
    """Trace λ(μ) pour μ ∈ [mu_min, mu_max] (zones chaotiques λ > 0 colorées)."""
    mus = np.linspace(mu_min, mu_max, n_mu)
    lam = exposant_lyapunov(app, [mus], **options)
    ax.axhline(0, color="0.5", lw=0.8, ls="--")
    ax.plot(mus, lam, color="tab:blue", lw=0.6)
    ax.fill_between(mus, 0, lam, where=lam > 0, color="tab:blue", alpha=0.25, lw=0)
    ax.set_xlim(mu_min, mu_max)
    ax.set_xlabel(r"$\mu$")
    ax.set_ylabel(r"$\lambda(\mu)$")
    return mus, lam
