# Archive : le dossier d'origine

Ce dossier garde la trace du travail tel qu'il était avant le ménage. Le code à utiliser est
dans [`chaos/`](../chaos), qui reprend tout ce qui est ici (voir le [README principal](../README.md)).

- [`code/`](code) : les scripts et notebooks d'origine. Le code n'a pas été modifié, mais les
  sorties des notebooks (images, messages d'erreur) ont été vidées, ce qui fait passer leur poids
  de 4,7 Mo à 60 Ko.
- [`apercus/`](apercus) : les figures d'origine, réduites à 1 200 pixels de large en JPEG. Les
  originaux faisaient 161 Mo au total, jusqu'à 32 000 × 18 000 pixels, et ne sont pas versionnés.

Les dates sont celles de la dernière modification des fichiers.

## Code

| Fichier | Modifié le | Contenu | Remarques |
| --- | --- | --- | --- |
| [`CodeDiagramme.py`](code/CodeDiagramme.py) | 29/05/2023 | Diagramme de bifurcation de la suite logistique (`feigenbaum`) : boucle Python et `plt.scatter`. | Le premier programme. Il sauvegarde dans `300dpi.png`, mais à 500 dpi. |
| [`FonctionCarre.py`](code/FonctionCarre.py) | 29/05/2023 | Uniquement `f(r, x) = r·x·√(1−x)`, à coller à la place de la logistique. | La docstring est restée celle de la logistique. |
| [`FonctionSinus.py`](code/FonctionSinus.py) | 29/05/2023 | Uniquement `f(r, x) = r·sin(πx)`. | `math` n'est pas importé : `NameError` dès l'appel. |
| [`TIPE.ipynb`](code/TIPE.ipynb) | 10/01/2026 | Diagrammes de bifurcation de la tente, de la racine, du sinus et de −μx³ ln x ; sensibilité aux conditions initiales (μ = 4) ; toile d'araignée interactive (ipywidgets). | La légende affiche u₀ = 0,5 alors que le calcul utilise 0,51. `plt.figsize = (3840, 1080)` n'a aucun effet. |
| [`TIPE2K25.ipynb`](code/TIPE2K25.ipynb) | 05/09/2025 | Diagramme de bifurcation et exposant de Lyapunov (`feigenbaum_lyapunov`) ; fractale AB, en deux versions. S'y ajoutent la connexité des graphes aléatoires et un parcours en profondeur. | `savefig` est appelé avant `xlabel`. La palette `[(0, 'blue'),('white') (1, 'black')]` provoque une `TypeError`. Les deux dernières cellules (graphes) sont hors sujet. |
| [`TIPE2K25_copy.ipynb`](code/TIPE2K25_copy.ipynb) (`TIPE2K25 copy.ipynb`) | 05/09/2025 | Variante : diagramme de bifurcation vectorisé avec numpy, Lyapunov, fractale AB à 2 000 dpi, « Zircon City ». | `MemoryError` (1,92 Gio) à la sauvegarde à 2 000 dpi, et calcul de Zircon City interrompu. `extent=(2, 4, 2, 4)` est codé en dur, donc les axes de Zircon City, calculée sur [3, 4]², sont faux. |
| [`Images.py`](code/Images.py) | 27/01/2025 | Fractale de Markus-Lyapunov (motif AB), publiée seule sur GitHub avant la réorganisation. | Version déjà nettoyée : `extent` suit les bornes du calcul. Grille de 2 000 × 2 000 en double boucle Python, sauvegarde à 2 000 dpi. |
| [`ListingCode.ipynb`](code/ListingCode.ipynb) | 13/01/2026 | Fractales AB puis BA, avec la double boucle d'origine. | `os`, `pickle` et `imageio` sont importés sans être utilisés. La palette `[(0, 'blue'),('white') ,(1, 'black')]` provoque une `ValueError`. Le premier calcul a été interrompu. |
| [`codes_RJMI.ipynb`](code/codes_RJMI.ipynb) | 11/01/2026 | Le travail découpé en questions (4, 5, 6 et 8) : suite pour μ = 0,5, diagrammes de bifurcation vectorisés, Lyapunov, fractale AB. | La dernière cellule est une version à trous (`u = ...`) de la précédente. |
| [`LEFICHIERTEST.py`](code/LEFICHIERTEST.py) | 13/01/2026 | Fractale de Markus-Lyapunov pour l'application sinus, sur une grille de 1 000 × 1 000. | `lyapunov_sab` est définie deux fois. L'exposant est faux, car il utilise la dérivée de la logistique, μ(1 − 2x), au lieu de πμ cos(πx). C'est la seule version où `extent` suit les bornes du calcul. |

## Figures

| Aperçu | Fichier d'origine | Créé le | Contenu | Remarques |
| --- | --- | --- | --- | --- |
| <img src="apercus/Essai500DPI.jpg" width="150"> | `Essai500DPI.png`<br>3 200 × 2 400 | 25/03/2023 | Bifurcation de la logistique, μ ∈ [2,4 ; 4]. | Essai de résolution (500 dpi). |
| <img src="apercus/High_resoltion.jpg" width="150"> | `High resoltion.png`<br>3 200 × 2 400 | 26/03/2023 | Idem. | Idem. |
| <img src="apercus/300dpi.jpg" width="150"> | `300dpi.png`<br>3 200 × 2 400 | 29/05/2023 | Bifurcation de μx√(1−x), μ ∈ [2 ; 2,6]. | `CodeDiagramme.py` avec la fonction de `FonctionCarre.py`, sauvegardée à 500 dpi malgré son nom. |
| <img src="apercus/SuiteMu.jpg" width="150"> | `SuiteMu.png`<br>4 480 × 3 360 | 05/06/2023 | Bifurcation de la logistique, μ ∈ [2,8 ; 4], avec μ₁, μ₂ et μ∞ en abscisse. | Refaite dans [`cascade_feigenbaum.png`](../figures/cascade_feigenbaum.png). |
| <img src="apercus/SineMap.jpg" width="150"> | `SineMap.png`<br>4 480 × 3 360 | 03/05/2024 | Bifurcation de μ sin(πx), μ ∈ [0,7 ; 1]. | Refaite dans [`universalite.png`](../figures/universalite.png). |
| <img src="apercus/Satan.jpg" width="150"> | `Satan.png`<br>3 200 × 2 400 | 03/05/2024 | Tentative avec f(μ, x) = −μx³ ln x, μ ∈ [0 ; 4,1]. | Figure vide. Pour μ ≤ 4,1, toutes les orbites tombent sur le point fixe 0, super-attractif, où x³ ln x vaut NaN en flottants (0 × (−∞)). Cycles et chaos n'apparaissent qu'au-delà de μ ≈ 5,5, et jusqu'à 3e ≈ 8,15. |
| <img src="apercus/Markus-Lyapunov.jpg" width="150"> | `Markus-Lyapunov.png`<br>9 000 × 6 750 | 05/05/2024 | Première fractale de Markus-Lyapunov (motif AB). | Les axes sont gradués en numéros de pixels (pas d'`extent`) ; palette jaune et bleu. |
| <img src="apercus/Lyapunov_AB.jpg" width="150"> | `Lyapunov_AB.png`<br>15 000 × 15 000 | 08/05/2024 | Fractale AB sur [2, 4]². | |
| <img src="apercus/Lyapunov_BA.jpg" width="150"> | `Lyapunov_BA.png`<br>15 000 × 15 000 | 08/05/2024 | Fractale BA sur [2, 4]². | Presque identique à AB : décaler le motif ne change pas l'exposant. Les différences viennent des zones où plusieurs attracteurs coexistent. |
| <img src="apercus/Test_MArkus_Ne=50.jpg" width="150"> | `Test_MArkus_Ne=50.png`<br>15 000 × 15 000 | 08/05/2024 | Fractale AB avec 50 répétitions de régime transitoire. | |
| <img src="apercus/Test_MArkus_Ne=200.jpg" width="150"> | `Test_MArkus_Ne=200.png`<br>15 000 × 15 000 | 08/05/2024 | Idem avec 200 répétitions. | Quasiment aucune différence : 50 suffisent. |
| <img src="apercus/ZIRCON.jpg" width="150"> | `ZIRCON.png`<br>1 335 × 778 | 17/05/2024 | « Zircon City » : motif BBBBBBAAAAAA sur [3, 4]². | Axes faux : la figure est graduée de 2 à 4. |
| <img src="apercus/Zircon_city.jpg" width="150"> | `Zircon_city.png`<br>32 000 × 18 000 (21 Mo) | 19/05/2024 | Idem, sauvegardée à 2 000 dpi. | Mêmes axes faux. Refaite dans [`markus_lyapunov_zircon.png`](../figures/markus_lyapunov_zircon.png). |
| <img src="apercus/FonctionLogistique.jpg" width="150"> | `FonctionLogistique.png`<br>8 400 × 3 600 | 29/05/2024 | Bifurcation de la **tente**, μ ∈ [1 ; 2]. | Nom trompeur : ce n'est pas la logistique. La légende de l'axe des abscisses est coupée. |
| <img src="apercus/Racine.jpg" width="150"> | `Racine.png`<br>7 500 × 4 500 | 29/05/2024 | Bifurcation de μx√(1−x), μ ∈ [2,2 ; 2,598]. | Refaite dans [`universalite.png`](../figures/universalite.png). |
| <img src="apercus/TENTmap.jpg" width="150"> | `TENTmap.png`<br>3 967 × 2 562 | 02/06/2024 | Bifurcation de la tente, titrée « avec disjonction de cas » (le `if` de sa définition). | Refaite dans [`universalite.png`](../figures/universalite.png). |
| <img src="apercus/liapunov_gpt.jpg" width="150"> | `liapunov_gpt.png`<br>12 000 × 7 500 | 09/12/2024 | Essai de superposition bifurcation + exposant de Lyapunov, μ ∈ [2,8 ; 4]. | Raté : l'axe vertical va de −5 à 1 et la courbe de λ n'apparaît pas. |
| <img src="apercus/feigenbaum_lyapunov.jpg" width="150"> | `feigenbaum_lyapunov.png`<br>4 800 × 2 400 | 10/12/2024 | Bifurcation et λ(μ) sur deux graphes, μ ∈ [2,4 ; 4]. | `feigenbaum_lyapunov_gpt.png` en était une copie identique, octet pour octet. |
| <img src="apercus/lyapunov_gpt.jpg" width="150"> | `lyapunov_gpt.png`<br>9 000 × 6 750 | 10/12/2024 | Bifurcation et λ(μ) superposés, μ ∈ [2,5 ; 4]. | |
| <img src="apercus/bifurcation.jpg" width="150"> | `bifurcation.png`<br>15 634 × 9 823 | 10/12/2024 | Bifurcation de la logistique, vectorisée avec numpy, μ ∈ [2,8 ; 4], 20 conditions initiales aléatoires. | Points d'un pixel à 1 200 dpi : presque invisibles. |
| <img src="apercus/Bifurcation_Diagramm.jpg" width="150"> | `Bifurcation_Diagramm.png`<br>25 500 × 12 000 (44 Mo) | 14/12/2024 | Diagramme complet, μ ∈ [0 ; 4], ordonnée « valeurs d'adhérence ». | Le code qui l'a produit n'est pas dans le dossier. |
| <img src="apercus/Markus-Lyapunov_2-4_test.jpg" width="150"> | `Markus-Lyapunov_[2,4]_test.png`<br>18 000 × 13 500 | 14/12/2024 | Test de palette sur une grille d'environ 15 × 15 points. | |
| <img src="apercus/Markus-Lyapunov_2-4_test_50.jpg" width="150"> | `Markus-Lyapunov_[2,4]_test_50.png`<br>18 000 × 13 500 | 14/12/2024 | Idem, sur une grille plus fine. | |
| <img src="apercus/Zircon_city_2.jpg" width="150"> | `Zircon_city_2.png`<br>32 000 × 18 000 (14 Mo) | 25/12/2024 | « Zircon City » (motif BBBBBBAAAAAA) sur [2, 4]², publiée sur GitHub. | Axes corrects cette fois. |
| <img src="apercus/lyapunov.jpg" width="150"> | `lyapunov.png`<br>9 000 × 6 750 | 10/01/2026 | Bifurcation et λ(μ) superposés, μ ∈ [2,5 ; 4] : la figure du rapport, régénérée. | Refaite dans [`lyapunov_logistique.png`](../figures/lyapunov_logistique.png). |
| <img src="apercus/Markus-Lyapunov_2-4.jpg" width="150"> | `Markus-Lyapunov_[2,4].png`<br>24 000 × 18 000 | 10/01/2026 | Fractale AB sur [2, 4]², sauvegardée à 2 000 dpi. | `Markus-Lyapunov_[2,4]_20001pixels.png` en était une copie identique, et `..._2000pixels.png` une autre exécution du même calcul. Refaite dans [`markus_lyapunov_AB.png`](../figures/markus_lyapunov_AB.png). |

## Non conservé

| Fichier | Modifié le | Pourquoi |
| --- | --- | --- |
| `Test.ipynb` | 13/01/2026 | Une seule cellule, vide, dont la sortie était une fractale AB. Il n'y a pas de code à garder. |
| `spy500_monthly.csv` | 18/03/2025 | Série boursière mensuelle de 1988 à 2025 (S&P 500, d'après le nom). Aucun code ne l'utilise. |
| `feigenbaum_lyapunov_gpt.png`, `Markus-Lyapunov_[2,4]_20001pixels.png` | | Copies identiques d'autres images. |
| `Markus-Lyapunov_[2,4]_2000pixels.png` | 10/01/2026 | Même calcul que `Markus-Lyapunov_[2,4].png`. |
| Les 28 images en pleine résolution | | Remplacées par les aperçus ci-dessus, et par les figures régénérées dans [`figures/`](../figures). |
