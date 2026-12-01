"""Code du TIPE « Suite logistique et chaos déterministe » (MP*, 2024-2025).

Modules :

- :mod:`chaos.applications` : les applications f(μ, x) étudiées (logistique, sinus, racine, tente) ;
- :mod:`chaos.trajectoires` : termes de la suite, sensibilité aux conditions initiales, toile d'araignée ;
- :mod:`chaos.bifurcation`  : diagramme de bifurcation (Feigenbaum) ;
- :mod:`chaos.lyapunov`     : exposant de Lyapunov ;
- :mod:`chaos.markus`       : fractales de Markus-Lyapunov ;
- :mod:`chaos.figures`      : les figures du TIPE (``python -m chaos`` pour les régénérer).
"""

from .applications import APPLICATIONS, LOGISTIQUE, RACINE, SINUS, TENTE, Application
from .bifurcation import densite_bifurcation, trace_bifurcation
from .lyapunov import exposant_lyapunov, trace_lyapunov
from .markus import fractale, trace_fractale
from .trajectoires import suite, trace_sensibilite, trace_toile

__all__ = [
    "APPLICATIONS",
    "LOGISTIQUE",
    "RACINE",
    "SINUS",
    "TENTE",
    "Application",
    "densite_bifurcation",
    "exposant_lyapunov",
    "fractale",
    "suite",
    "trace_bifurcation",
    "trace_fractale",
    "trace_lyapunov",
    "trace_sensibilite",
    "trace_toile",
]
