# ADR-01 : Choix du langage et de l'organisation du code

- **Statut** : accepté
- **Décision prise** : séance 1 (sprint 0). **Rédigée** : séance 4.

## Contexte

L'énoncé laisse le choix entre Python, Java et les technologies web. L'application doit permettre à une équipe
de jouer au planning poker (configuration, vote caché, révélation, règles de validation, export et sauvegarde).
Le moteur de règles doit pouvoir être testé sans lancer l'interface, et le projet doit avoir une intégration continue.
Nous sommes deux, avec un temps limité (5 séances de 2 h) et une interface qui doit donner envie de jouer.

## Décision

- **Langage** : Python 3.
- **Framework** : Flask, qui sert une page web et une petite API JSON (`/api/...`).
- **Interface** : page web en HTML, JavaScript et Bootstrap 5, qui appelle l'API.
- **Organisation en couches**, sans dépendance du bas vers le haut :
  - `src/capi/regles.py` : moteur de règles de validation, logique pure ;
  - `src/capi/partie.py` : état de la partie (joueurs, votes, tours, export, sauvegarde), sans Flask ;
  - `src/capi/backlog.py` : chargement et validation du backlog JSON ;
  - `src/capi/routes.py`, `templates/`, `static/` : interface web.

## Alternatives écartées

| Alternative | Pourquoi nous ne l'avons pas retenue |
|---|---|
| Python en console | Peu ergonomique, ne donne pas envie de jouer, et rend le mode distant (bonus) difficile. |
| Java (Swing ou JavaFX) | Plus de code pour une interface soignée, et un outillage de test et de CI plus lourd pour le temps disponible. |
| Application web entièrement en JavaScript | La logique de jeu serait mêlée à l'interface, donc plus difficile à tester seule. |

## Conséquences

- **Positif** : le moteur et l'état de la partie se testent directement avec pytest, sans serveur ni navigateur.
  La CI GitHub Actions lance ces tests et génère la documentation. Le mode web ouvre la voie au mode distant.
- **Négatif** : l'état de la partie est gardé en mémoire (une seule salle, perdu au redémarrage du serveur).
  C'est pour cela que la sauvegarde JSON (carte café) est le seul moyen de reprendre une partie.
- **À suivre** : si le mode distant est développé, l'état devra être stocké hors de la mémoire du processus.
