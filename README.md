# Suite logistique et chaos déterministe

Code du TIPE de classes préparatoires (MP\*, 2024-2025) — Thomas Taalbi

*English version below.*

<p align="center">
  <img src="figures/markus_lyapunov_zircon.png" width="460" alt="Fractale de Markus-Lyapunov « Zircon City »">
</p>

## Le projet

**Comment quantifier le chaos ?** On étudie la suite logistique, un modèle très simple de
dynamique de population :

$$u_{n+1} = \mu\,u_n(1-u_n), \qquad u_0 \in [0, 1],\ \mu \in [0, 4].$$

Selon la valeur de $\mu$, la suite converge, oscille entre 2, 4, 8… valeurs, ou devient
chaotique. Ce dépôt contient le code Python qui produit les figures du TIPE.

| | |
| --- | --- |
| ![Diagramme de bifurcation](figures/cascade_feigenbaum.png) | **Diagramme de bifurcation (Feigenbaum).** Les valeurs prises par la suite en fonction de $\mu$ : doublements de période, puis chaos au-delà de $\mu_\infty \approx 3{,}57$. |
| ![Exposant de Lyapunov](figures/lyapunov_logistique.png) | **Exposant de Lyapunov.** Il mesure le chaos : $\lambda < 0$ quand la suite se stabilise, $\lambda > 0$ quand elle est chaotique. |
| ![Sensibilité aux conditions initiales](figures/sensibilite.png) | **Sensibilité aux conditions initiales.** Deux suites qui partent à $10^{-9}$ près deviennent complètement différentes. |
| ![Universalité](figures/universalite.png) | **Universalité.** D'autres fonctions ($\mu\sin(\pi x)$, $\mu x\sqrt{1-x}$) donnent le même diagramme, mais pas la tente. |
| ![Fractale de Markus-Lyapunov AB](figures/markus_lyapunov_AB.png) | **Fractales de Markus-Lyapunov.** On alterne deux paramètres $a$ et $b$ selon un motif (AB, BBBBBBAAAAAA…) et on colorie chaque point selon $\lambda$ : jaune = stable, bleu = chaos. |

## Utilisation

```bash
pip install -r requirements.txt
python -m chaos          # régénère toutes les figures dans figures/
pytest                   # lance les tests
```

Le notebook [`notebooks/exploration.ipynb`](notebooks/exploration.ipynb) permet de jouer avec
la suite en direct (toile d'araignée, zoom sur le diagramme, fractales).

## Organisation

- [`chaos/`](chaos) : le code (applications étudiées, bifurcations, exposant de Lyapunov, fractales)
- [`figures/`](figures) : les figures générées
- [`notebooks/`](notebooks) : exploration interactive
- [`tests/`](tests) : tests automatiques
- [`archive/`](archive) : le code et les figures d'origine du TIPE, tels qu'ils étaient

---

# Logistic map and deterministic chaos

Code for my French *classes préparatoires* research project (TIPE, MP\*, 2024-2025) — Thomas Taalbi

## The project

**How can chaos be quantified?** The project studies the logistic map, a very simple model of
population dynamics:

$$u_{n+1} = \mu\,u_n(1-u_n), \qquad u_0 \in [0, 1],\ \mu \in [0, 4].$$

Depending on $\mu$, the sequence converges, oscillates between 2, 4, 8… values, or becomes
chaotic. This repository contains the Python code that produces the project's figures:

- **Bifurcation (Feigenbaum) diagram**: the values taken by the sequence as a function of $\mu$,
  showing period doubling and then chaos beyond $\mu_\infty \approx 3.57$.
- **Lyapunov exponent**: a measure of chaos, with $\lambda < 0$ when the sequence settles down and
  $\lambda > 0$ when it is chaotic.
- **Sensitivity to initial conditions**: two sequences starting $10^{-9}$ apart end up completely
  different.
- **Universality**: other maps ($\mu\sin(\pi x)$, $\mu x\sqrt{1-x}$) give the same diagram, but
  the tent map does not.
- **Markus-Lyapunov fractals**: two parameters $a$ and $b$ alternate following a pattern (AB,
  BBBBBBAAAAAA…), and each point is colored by $\lambda$: yellow means stable, blue means chaos.

## Usage

```bash
pip install -r requirements.txt
python -m chaos          # regenerates every figure into figures/
pytest                   # runs the tests
```

The notebook [`notebooks/exploration.ipynb`](notebooks/exploration.ipynb) lets you play with the
sequence interactively (cobweb plot, zoom into the diagram, fractals).

## Layout

- [`chaos/`](chaos): the code (maps, bifurcations, Lyapunov exponent, fractals)
- [`figures/`](figures): generated figures
- [`notebooks/`](notebooks): interactive exploration
- [`tests/`](tests): automated tests
- [`archive/`](archive): the original code and figures of the project, as they were
