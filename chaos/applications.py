"""Les applications f(μ, ·) : [0, 1] → [0, 1] étudiées dans le TIPE.

La suite étudiée est toujours u_{n+1} = f(μ, u_n). Chaque application est fournie avec :

- sa dérivée par rapport à x, indispensable pour l'exposant de Lyapunov ;
- ``mu_max``, la plus grande valeur de μ pour laquelle [0, 1] reste stable par f ;
- ``x_critique``, l'abscisse du maximum de f(μ, ·) : c'est le bon point de départ pour
  trouver l'attracteur, car l'orbite du point critique est attirée par le cycle attractif
  quand il existe.

Les quatre applications ont toutes un unique maximum (applications « unimodales »). Les
trois premières ont un sommet arrondi (quadratique) et présentent la même cascade de
doublements de période que la suite logistique (universalité de Feigenbaum). La tente,
elle, a un sommet anguleux : son diagramme de bifurcation est complètement différent.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

import numpy as np

Fonction = Callable[[np.ndarray, np.ndarray], np.ndarray]


@dataclass(frozen=True)
class Application:
    """Une application f(μ, x), sa dérivée et son domaine d'étude."""

    nom: str
    formule: str  # en LaTeX (sans les $), pour les titres des figures
    f: Fonction
    derivee: Fonction  # ∂f/∂x (μ, x)
    mu_max: float
    x_critique: float

    def __call__(self, mu, x):
        return self.f(mu, x)


def _logistique(mu, x):
    return mu * x * (1 - x)


def _d_logistique(mu, x):
    return mu * (1 - 2 * x)


def _tente(mu, x):
    return mu * np.minimum(x, 1 - x)


def _d_tente(mu, x):
    return np.where(x < 0.5, mu, -mu)


def _sinus(mu, x):
    return mu * np.sin(np.pi * x)


def _d_sinus(mu, x):
    return np.pi * mu * np.cos(np.pi * x)


def _racine(mu, x):
    # max(…, 0) : protège la racine des arrondis (x = 1 + 1e-16) quand μ = mu_max
    return mu * x * np.sqrt(np.maximum(1 - x, 0))


def _d_racine(mu, x):
    with np.errstate(divide="ignore"):  # tangente verticale en x = 1
        return mu * (2 - 3 * x) / (2 * np.sqrt(np.maximum(1 - x, 0)))


LOGISTIQUE = Application(
    nom="logistique",
    formule=r"\mu\,x\,(1-x)",
    f=_logistique,
    derivee=_d_logistique,
    mu_max=4.0,
    x_critique=0.5,
)

TENTE = Application(
    nom="tente",
    formule=r"\mu\,\min(x,\ 1-x)",
    f=_tente,
    derivee=_d_tente,
    mu_max=2.0,
    x_critique=0.5,
)

SINUS = Application(
    nom="sinus",
    formule=r"\mu\,\sin(\pi x)",
    f=_sinus,
    derivee=_d_sinus,
    mu_max=1.0,
    x_critique=0.5,
)

RACINE = Application(
    nom="racine",
    formule=r"\mu\,x\sqrt{1-x}",
    f=_racine,
    derivee=_d_racine,
    mu_max=3 * np.sqrt(3) / 2,  # le maximum de x√(1-x) vaut 2/(3√3), atteint en 2/3
    x_critique=2 / 3,
)

APPLICATIONS = {app.nom: app for app in (LOGISTIQUE, SINUS, RACINE, TENTE)}
