# ADR-02 : Décisions sur les règles de validation

- **Date** : À COMPLÉTER (décisions prises en séance 2 et au sprint 2, rédigée en séance 4)
- **Statut** : acceptée
- **Auteurs** : À COMPLÉTER (A et B du binôme B1-2)
- **Liens** : US-01 à US-03 (règles), `rendus/R2.md` (table de décision, lignes 1 à 8), CA-05.x et CA-06.x (café, sauvegarde, export), `tests/test_integration.py`

## Contexte

L'énoncé fixe le cadre : règle stricte obligatoire, au moins une autre règle, et le premier tour de chaque
fonctionnalité se joue à l'unanimité. Plusieurs cas n'étaient pas définis : arrondi, égalités, cartes « ? » et café.
Notre table de décision (R2) en a fait apparaître certains. Ce document garde les choix réellement appliqués par
`src/capi/regles.py` et `src/capi/partie.py`.

## Décision

Nous gardons les neuf choix suivants, tels qu'appliqués dans le code :

| # | Décision | Pourquoi | Où |
|---|---|---|---|
| 1 | Au tour 1, unanimité exigée pour toutes les règles. | Exigence de l'énoncé : garantit une discussion si les avis divergent. | `evaluer_vote`, lignes 1 à 3 de la table |
| 2 | Moyenne et médiane sont arrondies à la **carte la plus proche** du jeu. | Le résultat doit être une carte jouable, pas une valeur intermédiaire. | `_carte_la_plus_proche` |
| 3 | À égale distance de deux cartes, on prend la **plus haute**. | Choix prudent : en cas de doute, mieux vaut ne pas sous-estimer un effort. | `_carte_la_plus_proche` |
| 4 | Une carte « ? » ou « café » parmi les votes empêche la validation : **revote**. | Un joueur qui ne sait pas estimer ne doit pas être ignoré : il faut lever son doute par la discussion. | `evaluer_vote`, lignes 5, 6 et 8 |
| 5 | Nous **n'avons pas retenu** l'idée de la ligne 8 (« passer à une autre fonctionnalité »). | L'énoncé dit que, si la fonctionnalité n'est pas validée, on revote. Une troisième issue compliquerait le moteur et la boucle de jeu. | `evaluer_vote` |
| 6 | Nous **n'avons pas retenu** l'idée de la ligne 6 (ignorer le « ? » et valider les autres votes). | Elle rendrait possible une validation à deux sur trois sans l'avis du troisième joueur. | `evaluer_vote` |
| 7 | Si **tous** les joueurs jouent café : la partie est mise en pause, sans verdict, et sauvegardée. Un seul café fait seulement revoter. | Exigence de l'énoncé (carte café) ; le café d'un seul joueur n'a pas à arrêter l'équipe. | `Partie.reveler` |
| 8 | Majorité absolue : plus de la moitié des votes. Majorité relative : carte strictement en tête, **égalité en tête = revote**. | Définitions usuelles ; l'égalité n'a pas de gagnant. | `regle_majorite_absolue`, `regle_majorite_relative` |
| 9 | Une règle se définit par une fonction décorée `@regle("nom")`. | Ajouter une règle ne modifie ni les règles existantes ni `evaluer_vote`, et la règle apparaît seule dans le menu. | `regle`, test `test_ajouter_une_regle_ne_modifie_pas_les_autres` |

## Écarts entre la table R2 et l'implémentation

- **Ligne 4** (médiane, tour 2, votes 13, 21, 34) : la table attendait un revote. Le moteur valide à **20**, car la règle
  choisie s'applique dès le tour 2 et la médiane (21) se ramène à la carte la plus proche. Nous avons conservé le comportement
  du moteur, conforme à l'énoncé. Les cartes 21 et 34 n'appartiennent d'ailleurs pas à notre jeu (0, 1, 2, 3, 5, 8, 13, 20, 40, 100).
- **Ligne 7** (« arrondi », tour 1) : « arrondi » n'est pas une règle. La ligne attend un revote, ce qui reste vrai parce que
  l'unanimité est exigée au tour 1.
- **Lignes 6 et 8** : les décisions écrites dans R2 (ignorer le « ? », passer la fonctionnalité) ont été remplacées par
  les décisions 5 et 6 ci-dessus. Le résultat attendu de ces lignes (revote) est inchangé.

## Options envisagées

- Arrondir vers le bas à égalité : écarté, il sous-estime l'effort.
- Ignorer les cartes « ? » dans les calculs : écarté (décision 6).
- Valider automatiquement au bout de N tours : non retenu, l'énoncé demande de revoter tant que la fonctionnalité n'est pas validée.

## Conséquences

- **Positives** : le comportement est prévisible et testé (`tests/test_integration.py`, `tests/test_integration_moteur.py`, `tests/test_sauvegarde.py`).
- **Négatives** (ce que nous acceptons de perdre) : une fonctionnalité qui divise l'équipe peut produire plusieurs tours ; le chronomètre de discussion (bonus) n'est pas implémenté.
- **Ce qui nous ferait revenir sur cette décision** : un retour de l'enseignant sur la table R2, ou un besoin de règle supplémentaire.
- À noter : les cartes hors du jeu (par exemple 21) sont acceptées par le moteur comme des nombres, la validation du jeu de cartes étant faite
  à l'enregistrement du vote (`Partie.voter`).
