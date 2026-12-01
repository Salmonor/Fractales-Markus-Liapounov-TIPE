"""Catalogue des figures du TIPE, régénérées avec le code propre.

Chaque fonction construit une figure matplotlib à partir des mêmes paramètres que le
code d'origine (voir ``archive/``). Elles sont appelées par ``python -m chaos``.
L'option ``rapide`` réduit la résolution et le nombre d'itérations pour obtenir un
aperçu en quelques secondes.
"""

from __future__ import annotations

from typing import Callable

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.figure import Figure

from .applications import LOGISTIQUE, RACINE, SINUS, TENTE
from .bifurcation import trace_bifurcation
from .lyapunov import trace_lyapunov
from .markus import fractale, trace_fractale
from .trajectoires import trace_sensibilite, trace_toile

# Valeurs de μ des premières bifurcations de la suite logistique. Les écarts
# μ_{n+1} - μ_n décroissent géométriquement, de raison 1/δ avec δ ≈ 4,6692
# (constante de Feigenbaum), et les μ_n s'accumulent en μ∞, où commence le chaos.
MU_1 = 3.0
MU_2 = 1 + np.sqrt(6)
MU_INFINI = 3.5699456718695445

FIGURES: dict[str, Callable[..., Figure]] = {}


def _enregistre(fonction):
    FIGURES[fonction.__name__] = fonction
    return fonction


def _options_bifurcation(rapide: bool, n_mu: int, n_cases: int) -> dict:
    if rapide:
        return dict(n_mu=n_mu // 4, n_cases=n_cases // 4, n_transitoire=300, n_points=300)
    return dict(n_mu=n_mu, n_cases=n_cases, n_transitoire=1000, n_points=2000)


def _marque_bifurcations(ax):
    for mu in (MU_1, MU_2, MU_INFINI):
        ax.axvline(mu, color="tab:red", lw=0.8, ls=":")


@_enregistre
def cascade_feigenbaum(rapide: bool = False) -> Figure:
    """Diagramme de bifurcation de la suite logistique, avec μ1, μ2 et μ∞."""
    fig, ax = plt.subplots(figsize=(10, 5.5), layout="constrained")
    trace_bifurcation(ax, LOGISTIQUE, 2.8, 4.0, **_options_bifurcation(rapide, 2800, 1500))
    _marque_bifurcations(ax)
    ax.set_xticks([2.8, MU_1, MU_2, MU_INFINI, 4.0])
    ax.set_xticklabels(["2.8", r"$\mu_1$", r"$\mu_2$", r"$\mu_\infty$", "4"])
    ax.set_title(r"Suite logistique $u_{n+1} = \mu\,u_n(1-u_n)$ : doublements de période, puis chaos")
    return fig


@_enregistre
def sensibilite(rapide: bool = False) -> Figure:
    """Deux suites logistiques (μ = 4) dont les premiers termes diffèrent de 10⁻⁹."""
    fig, ax = plt.subplots(figsize=(10, 4.5), layout="constrained")
    trace_sensibilite(ax, LOGISTIQUE, 4.0, 0.51, ecart=1e-9, n=40)
    ax.set_title(r"Sensibilité aux conditions initiales ($\mu = 4$)")
    return fig


@_enregistre
def lyapunov_logistique(rapide: bool = False) -> Figure:
    """Diagramme de bifurcation et exposant de Lyapunov λ(μ) pour μ ∈ [2,5 ; 4]."""
    fig, (haut, bas) = plt.subplots(
        2, 1, figsize=(10, 8), sharex=True, layout="constrained", gridspec_kw=dict(height_ratios=[3, 2])
    )
    trace_bifurcation(haut, LOGISTIQUE, 2.5, 4.0, **_options_bifurcation(rapide, 2800, 1200))
    haut.set_xlabel("")
    haut.set_title("Suite logistique : diagramme de bifurcation et exposant de Lyapunov")
    iterations = dict(n_transitoire=200, n_iterations=200) if rapide else {}
    trace_lyapunov(bas, LOGISTIQUE, 2.5, 4.0, n_mu=700 if rapide else 2800, **iterations)
    bas.set_ylim(-1.6, 0.9)
    for ax in (haut, bas):
        _marque_bifurcations(ax)
    return fig


@_enregistre
def universalite(rapide: bool = False) -> Figure:
    """Diagrammes de bifurcation de quatre applications : logistique, sinus, racine, tente."""
    fig, axes = plt.subplots(2, 2, figsize=(12, 8), layout="constrained")
    cas = [(LOGISTIQUE, 2.8, 4.0), (SINUS, 0.7, 1.0), (RACINE, 2.2, RACINE.mu_max), (TENTE, 1.0, 2.0)]
    for ax, (app, mu_min, mu_max) in zip(axes.flat, cas):
        trace_bifurcation(ax, app, mu_min, mu_max, **_options_bifurcation(rapide, 1600, 1000))
        ax.set_title(f"{app.nom.capitalize()} : $f(\\mu, x) = {app.formule}$")
    fig.suptitle("Même cascade de doublements de période pour les sommets arrondis, pas pour la tente")
    return fig


@_enregistre
def toile_araignee(rapide: bool = False) -> Figure:
    """Diagrammes en toile d'araignée : cycle d'ordre 2 (μ = 3,2) et chaos (μ = 3,9)."""
    fig, (gauche, droite) = plt.subplots(1, 2, figsize=(12, 6), layout="constrained")
    trace_toile(gauche, LOGISTIQUE, 3.2, (0.1,), n=50, iterees=(1, 2))
    gauche.set_title(r"$\mu = 3.2$ : cycle d'ordre 2 (points fixes de $f\circ f$)")
    trace_toile(droite, LOGISTIQUE, 3.9, (0.1,), n=100, iterees=(1,))
    droite.set_title(r"$\mu = 3.9$ : régime chaotique")
    for ax in (gauche, droite):
        ax.legend(loc="upper left", fontsize=9)
    return fig


@_enregistre
def markus_lyapunov_AB(rapide: bool = False) -> Figure:
    """Fractale de Markus-Lyapunov pour le motif AB, (a, b) ∈ [2, 4]²."""
    a_lim = b_lim = (2.0, 4.0)
    L = fractale("AB", a_lim, b_lim, resolution=200 if rapide else 1000, n_transitoire=200, n_iterations=400)
    fig, ax = plt.subplots(figsize=(8, 8), layout="constrained")
    trace_fractale(ax, L, a_lim, b_lim)
    ax.set_title("Fractale de Markus-Lyapunov, motif AB")
    return fig


@_enregistre
def markus_lyapunov_zircon(rapide: bool = False) -> Figure:
    """Fractale de Markus-Lyapunov « Zircon City » : motif BBBBBBAAAAAA, (a, b) ∈ [3, 4]²."""
    a_lim = b_lim = (3.0, 4.0)
    L = fractale(
        "BBBBBBAAAAAA", a_lim, b_lim, resolution=200 if rapide else 1000, n_transitoire=20, n_iterations=50
    )
    fig, ax = plt.subplots(figsize=(8, 8), layout="constrained")
    trace_fractale(ax, L, a_lim, b_lim)
    ax.set_title("Fractale de Markus-Lyapunov, motif BBBBBBAAAAAA (« Zircon City »)")
    return fig
