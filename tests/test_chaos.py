"""Tests : résultats mathématiques connus + fidélité au code d'origine.

Lancer avec ``pytest`` depuis la racine du dépôt.
"""

import math

import numpy as np
import pytest

from chaos import (
    APPLICATIONS,
    LOGISTIQUE,
    TENTE,
    densite_bifurcation,
    exposant_lyapunov,
    fractale,
    suite,
)
from chaos.figures import FIGURES, MU_2


# --- Les applications ---------------------------------------------------------------


@pytest.mark.parametrize("app", APPLICATIONS.values(), ids=APPLICATIONS.keys())
def test_intervalle_stable(app):
    """Pour μ = mu_max, f envoie [0, 1] dans [0, 1] et atteint 1 au point critique."""
    x = np.linspace(0, 1, 100_001)
    y = app(app.mu_max, x)
    assert y.min() >= 0 and y.max() <= 1 + 1e-12
    assert app(app.mu_max, app.x_critique) == pytest.approx(1)


@pytest.mark.parametrize("app", APPLICATIONS.values(), ids=APPLICATIONS.keys())
def test_derivee(app):
    """La dérivée fournie coïncide avec un taux d'accroissement."""
    mu = 0.9 * app.mu_max
    x = np.linspace(0.05, 0.95, 91)
    x = x[np.abs(x - app.x_critique) > 0.01]  # la tente n'est pas dérivable au sommet
    h = 1e-6
    taux = (app(mu, x + h) - app(mu, x - h)) / (2 * h)
    assert np.allclose(app.derivee(mu, x), taux, rtol=1e-5, atol=1e-6)


# --- Trajectoires et bifurcations ---------------------------------------------------


def periode(mu, n_transitoire=100_000, n_max=64):
    """Période de l'attracteur de la suite logistique (n_max + 1 si pas de cycle trouvé)."""
    u = suite(LOGISTIQUE, mu, 0.5, n_transitoire + n_max)[n_transitoire:]
    for p in range(1, n_max + 1):
        if np.allclose(u[p:], u[:-p], atol=1e-6):
            return p
    return n_max + 1


def test_point_fixe():
    """Pour 1 < μ < 3, la suite converge vers 1 - 1/μ."""
    u = suite(LOGISTIQUE, 2.8, 0.1, 2000)
    assert u[-1] == pytest.approx(1 - 1 / 2.8)


@pytest.mark.parametrize(
    "mu, p",
    [(2.99, 1), (3.01, 2), (MU_2 - 0.01, 2), (MU_2 + 0.01, 4), (3.55, 8), (3.835, 3)],
)
def test_doublements_de_periode(mu, p):
    """Bifurcations en μ1 = 3 et μ2 = 1 + √6, cycle d'ordre 8, fenêtre d'ordre 3."""
    assert periode(mu) == p


def test_densite_bifurcation_cycle_2():
    """Pour μ = 3,2, tous les termes tombent dans exactement deux cases."""
    _, H = densite_bifurcation(LOGISTIQUE, 3.2, 3.2, n_mu=1, n_cases=1000, n_points=500)
    assert H.sum() == 500
    assert np.count_nonzero(H) == 2


# --- Exposant de Lyapunov -----------------------------------------------------------


def test_lyapunov_mu_4():
    """Pour μ = 4, λ = ln 2 (la suite est conjuguée au doublement de l'angle)."""
    lam = exposant_lyapunov(LOGISTIQUE, [4.0], x0=0.3, n_transitoire=100, n_iterations=200_000)
    assert lam == pytest.approx(math.log(2), abs=0.01)


def test_lyapunov_tente():
    """Pour la tente, |f'| = μ partout, donc λ = ln μ exactement."""
    mus = np.array([1.2, 1.5, 1.9])
    lam = exposant_lyapunov(TENTE, [mus], x0=0.3, n_transitoire=10, n_iterations=1000)
    assert np.allclose(lam, np.log(mus))


def test_ordre_et_chaos():
    """λ < 0 pour un cycle attractif, λ > 0 dans la zone chaotique, λ ≪ 0 au super-attractif."""
    mus = np.array([2.8, 3.2, 3.5, 3.9, 2.0])
    lam = exposant_lyapunov(LOGISTIQUE, [mus])
    assert (lam[:3] < 0).all()
    assert lam[3] > 0
    assert lam[4] < -100  # μ = 2 : u_n = 1/2 pour tout n, et f'(1/2) = 0


# --- Fractales de Markus-Lyapunov ---------------------------------------------------


def lyapunov_sab_origine(s, f, a, b, N_e, N):
    """Copie conforme de la fonction ``lyapunov_sab`` du code d'origine (archive/)."""
    u = 0.5
    lp_e = 0.0
    for n in range(N_e):
        for i in s:
            if i == "A":
                u = f(a, u)
            else:
                u = f(b, u)
    for n in range(N):
        for i in s:
            if i == "A":
                u = f(a, u)
                if a * (1 - 2 * u) != 0:
                    lp_e += math.log(abs(a * (1 - 2 * u)))
            else:
                u = f(b, u)
                if b * (1 - 2 * u) != 0:
                    lp_e += math.log(abs(b * (1 - 2 * u)))
    return lp_e / (N * len(s))


def test_markus_reproduit_le_code_d_origine():
    """Le calcul vectorisé redonne les valeurs de la double boucle d'origine."""
    n = 15
    a_lim, b_lim = (2.05, 3.95), (2.1, 3.9)  # évite les points super-attractifs exacts
    L = fractale("AB", a_lim, b_lim, resolution=n, n_transitoire=50, n_iterations=100)
    f = lambda r, x: r * x * (1 - x)
    reference = np.array(
        [
            [lyapunov_sab_origine("AB", f, a, b, 50, 100) for b in np.linspace(*b_lim, n)]
            for a in np.linspace(*a_lim, n)
        ]
    )
    # Seule différence : la dérivée est prise avant ou après l'itération, ce qui ne
    # change que les termes de bord de la somme.
    assert np.median(np.abs(L - reference)) < 1e-6
    assert np.mean(np.sign(L) == np.sign(reference)) > 0.98


def test_markus_diagonale_et_motif_decale():
    """Sur la diagonale a = b, on retrouve la suite logistique ; AB et BA coïncident."""
    mus = np.linspace(2.5, 3.9, 8)
    # 100 + 2000 répétitions du motif AB = 200 + 4000 itérations de la suite logistique
    diagonale = np.diag(fractale("AB", (2.5, 3.9), (2.5, 3.9), resolution=8, n_iterations=2000))
    lam = exposant_lyapunov(LOGISTIQUE, [mus], n_transitoire=200, n_iterations=4000)
    assert np.allclose(diagonale, lam)

    ab = fractale("AB", (2, 4), (2, 4), resolution=40)
    ba = fractale("BA", (2, 4), (2, 4), resolution=40)
    assert np.mean(np.sign(ab) == np.sign(ba)) > 0.9


def test_motif_invalide():
    with pytest.raises(ValueError):
        fractale("AC", (2, 4), (2, 4), resolution=4)


# --- Figures ------------------------------------------------------------------------


@pytest.mark.parametrize("nom", FIGURES)
def test_figures_rapides(nom, tmp_path):
    """Chaque figure se génère sans erreur (en basse résolution)."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    figure = FIGURES[nom](rapide=True)
    figure.savefig(tmp_path / f"{nom}.png", dpi=50)
    plt.close(figure)
    assert (tmp_path / f"{nom}.png").stat().st_size > 0
