# AI_LOG.md : journal d'usage de l'IA

> À placer à la racine du dépôt. À remplir **au fil de l'eau**, pas en fin de projet. Une entrée par tâche (pas par message), en 5 lignes.
> Rappel : l'IA était autorisée pour le **code de production** et la **configuration d'outils**. Pour finaliser le rendu, l'enseignant a ensuite autorisé
> l'usage de l'IA par un mail adressé à la classe le 19/12/2026 (rapprochement de la date de remise). Les entrées du 18 et 19/12 concernent donc aussi
> des tests, des docstrings et des documents : nous les déclarons ici.

## Outils utilisés (à remplir une fois)

| Outil | Modèle (si connu) | Mode (autocomplétion, chat, agent) | Fichier d'instructions pour agent versionné |
|---|---|---|---|
| Claude | Sonnet 5.5 | Mode chat | non |

## Entrées

### 2026-11-21 : Workflow CI GitHub Actions (R2)

- **Demande (résumé fidèle)** : écrire .github/workflows/ci.yml (push et PR vers main, installation, pytest), plus des explications sur la CI, les PR et le badge.
- **Résultat** : modifié
- **Ce que nous avons vérifié** : nous avons vérifié le run dans l'onglet Actions, et nous l'avons trouvé en rouge comme l'a demandé l'enseignant.
- **Ce que nous avons changé ou rejeté, et pourquoi** : nous avons changé les commentaires du YAML en les réécrivant avec nos mots.

### 2026-11-21 : Modification interface (app.js/app.css)

- **Demande (résumé fidèle)** : modifier l'interface de l'application afin qu'elle soit plus ergonomique (Bootstrap).
- **Résultat** : modifié
- **Ce que nous avons vérifié** : que le workflow n'a pas changé et que la logique derrière reste la même.
- **Ce que nous avons changé ou rejeté, et pourquoi** : nous avons changé les couleurs et les positions, car les couleurs ne correspondaient pas et le contraste ne tenait pas.

- ### 2026-11-21 : Modification interface(app.js/app.css)

- **Demande (résumé fidèle)** : Modifie le l'interface de l'application afin que ce soit plus ergonimique
- **Résultat** : <legerement modifié>
- **Ce que nous avons vérifié** : <Nous avons verifié que le workflow n'a pas changé et que la logique derriere reste la meme>
- **Ce que nous avons changé ou rejeté, et pourquoi** : <nous avons changer les couleurs et les positions car les couleurs ne correspondaient pas et le contraste ne tenait pas>

### 2026-11-22 : Moteur de règles de validation et intégration dans la boucle de vote (US-01, US-02, US-03)

- **Demande (résumé fidèle)** : implémenter `src/capi/regles.py` (`evaluer_vote`, règles strict, médiane, moyenne, majorités) à partir de nos tests `tests/test_integration.py`, fournis comme spécification avec interdiction de les modifier ; puis brancher le moteur dans `partie.py` et `routes.py` (verdict après révélation, nouveau tour, fonctionnalité suivante, choix de la règle) et mettre à jour la page web.
- **Résultat** : modifié
- **Ce que nous avons vérifié** : `py -m pytest` en local (92 tests réussis) ; CI verte (lien du run dans R2) ; lecture ligne à ligne de `regles.py` par le copilote.
- **Ce que nous avons changé ou rejeté, et pourquoi** : nous avons gardé `test_integration.py` dans `tests/` parce qu'il contient les fonctions de nos CA.

<<<<<<< HEAD
### 2026-12-19 : Export JSON, carte café, sauvegarde et reprise (sprint 2)

- **Demande (résumé fidèle)** : export JSON final (règle jouée et difficulté de chaque fonctionnalité) ; carte café jouée par tous = pause et sauvegarde JSON ; reprise depuis le menu. Fichiers : `partie.py`, `routes.py`, `index.html`, `app.js`, `exemples/sauvegarde_exemple.json`.
- **Résultat** : accepté
- **Ce que nous avons vérifié** : parcours complet dans le navigateur avec une carte café, téléchargement de la sauvegarde, reprise, export.
- **Ce que nous avons changé ou rejeté, et pourquoi** : certains bouts de codes trop long et trop complexes, on avait la peine a assimiler ou comprendre

=======
>>>>>>> origin/main
## Bilan (à compléter en séance 4, 3 lignes)

- Nombre d'entrées et de propositions rejetées ou corrigées : 
- Tâches où l'IA a fait gagner du temps : Workflow planning Poker
- Tâches où l'IA a fait perdre du temps :
