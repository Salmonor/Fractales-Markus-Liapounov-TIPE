"""Trajectoires individuelles : termes de la suite, sensibilité aux conditions
initiales et diagramme en toile d'araignée (« escalier » / « escargot »)."""

from __future__ import annotations

from collections.abc import Iterable

import numpy as np

from .applications import Application


def suite(app: Application, mu: float, x0: float, n: int) -> np.ndarray:
    """Les termes u_0, …, u_n de la suite u_{k+1} = f(μ, u_k) avec u_0 = x0."""
    u = np.empty(n + 1)
    u[0] = x0
    for k in range(n):
        u[k + 1] = app(mu, u[k])
    return u


def trace_sensibilite(ax, app: Application, mu: float, x0: float, *, ecart: float = 1e-9, n: int = 40):
    """Superpose deux trajectoires partant de x0 et de x0 + ``ecart``.

    En régime chaotique, l'écart initial est multiplié en moyenne par e^λ à chaque
    itération : avec λ = ln 2 (μ = 4), 10⁻⁹ devient de l'ordre de 1 en une trentaine
    d'itérations, et les deux suites n'ont alors plus rien à voir.
    """
    u = suite(app, mu, x0, n)
    v = suite(app, mu, x0 + ecart, n)
    puissance = np.log10(ecart)
    texte_ecart = f"10^{{{puissance:.0f}}}" if np.isclose(puissance, round(puissance)) else f"{ecart:g}"
    ax.plot(u, "-o", ms=3, lw=1, label=f"$u_0 = {x0:g}$")
    ax.plot(v, "-o", ms=3, lw=1, label=f"$u_0 = {x0:g} + {texte_ecart}$")
    ax.set_xlabel("$n$")
    ax.set_ylabel("$u_n$")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper left")
    return u, v


def trace_toile(
    ax,
    app: Application,
    mu: float,
    x0s: Iterable[float] = (0.5,),
    *,
    n: int = 100,
    iterees: Iterable[int] = (1,),
    transitoire: int = 0,
):
    """Diagramme en toile d'araignée de la suite, avec les graphes des itérées.

    - ``iterees`` : quelles itérées tracer (1 → f, 2 → f∘f, …) ; les points fixes de
      f∘f qui ne sont pas fixes pour f forment les cycles d'ordre 2, etc. ;
    - ``transitoire`` : nombre de termes ignorés au début, pour ne montrer que
      l'attracteur.
    """
    x = np.linspace(0, 1, 1000)
    y = x
    iterees = set(iterees)
    for k in range(1, max(iterees, default=0) + 1):
        y = app(mu, y)
        if k in iterees:
            if k == 1:
                ax.plot(x, y, color="tab:blue", lw=1.5, label="$f$")
            else:
                gris = 0.35 + 0.15 * (k - 2)  # f∘f, f∘f∘f, … de plus en plus clairs
                ax.plot(x, y, color=str(min(gris, 0.8)), lw=1, label=r"$f^{\circ %d}$" % k)
    ax.plot(x, x, "k--", lw=0.8, label="$y = x$")

    for x0, couleur in zip(x0s, ["tab:red", "tab:green", "tab:purple", "tab:brown"]):
        u = suite(app, mu, x0, transitoire + n)[transitoire:]
        # Sommets du chemin : (u0, 0 ou u0), (u0, u1), (u1, u1), (u1, u2), (u2, u2), …
        xs = np.repeat(u[:-1], 2)
        ys = np.empty_like(xs)
        ys[0] = 0 if transitoire == 0 else u[0]
        ys[1::2] = u[1:]
        ys[2::2] = u[1:-1]
        ax.plot(xs, ys, color=couleur, lw=0.8, marker="o", ms=2, label=f"orbite de $u_0 = {x0:g}$")

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect("equal")
    ax.set_xlabel("$u_n$")
    ax.set_ylabel("$u_{n+1}$")
