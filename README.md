# CAPI – Planning poker

Application web (Python / Flask) d'estimation de backlog en planning poker, en mode local :
tous les joueurs votent sur le même appareil, chacun son tour, sans voir les votes des autres.

## Installation et lancement

```bash
git clone <url-du-depot>
cd Projet-CAPI
python -m venv .venv
.venv\Scripts\activate          # Mac / Linux : source .venv/bin/activate
pip install -r requirements.txt
flask --app src/capi run --debug
```

Ouvrir ensuite http://127.0.0.1:5000.

## Déroulement d'une partie

1. **Joueurs** : nombre de joueurs, un pseudo par joueur, règle de validation. C'est aussi ici que l'on **reprend une partie sauvegardée**.
2. **Backlog** : charger un fichier JSON (voir `exemples/backlog_exemple.json`).
3. **Vote** : chaque joueur choisit son pseudo puis sa carte ; les votes restent cachés.
4. **Révélation** : quand tous ont voté, le moteur de règles rend son verdict : fonctionnalité validée (on passe à la suivante) ou nouveau tour.
5. **Fin** : un récapitulatif affiche la difficulté de chaque fonctionnalité, et l'**export JSON** peut être téléchargé.

Si **tous les joueurs jouent la carte café**, la partie est mise en pause : on télécharge la sauvegarde, puis on la recharge depuis le menu pour reprendre là où l'on s'était arrêté.

## Règles de validation

Au **premier tour** de chaque fonctionnalité, l'unanimité est exigée quelle que soit la règle.
À partir du deuxième tour, la règle choisie s'applique :

| Règle | Fonctionnement |
|---|---|
| `strict` | unanimité |
| `mediane` | médiane des votes, arrondie à la carte la plus proche |
| `moyenne` | moyenne des votes, arrondie à la carte la plus proche |
| `majorite_absolue` | une carte réunit plus de la moitié des votes |
| `majorite_relative` | une carte est strictement en tête |

Une carte « ? » ou « café » empêche toujours la validation : on revote (sauf si tous jouent café, voir ci-dessus).

Pour ajouter une règle, écrire une fonction décorée par `@regle("nom")` dans `src/capi/regles.py` :
les règles existantes ne sont pas modifiées et la nouvelle règle apparaît dans le menu.

## Formats JSON

**Backlog** (entrée) :

```json
{
  "projet": "Bibliothèque en ligne",
  "fonctionnalites": [
    { "id": "F1", "titre": "Rechercher un livre par titre" }
  ]
}
```

`titre` est obligatoire. `id` (unique) et `difficulte` (nombre ou `null`) sont facultatifs.

**Export final** (`estimations.json`, quand tout le backlog est estimé) : le même format, avec la règle jouée et la `difficulte` retenue pour chaque fonctionnalité.

```json
{
  "projet": "Bibliothèque en ligne",
  "regle": "moyenne",
  "fonctionnalites": [
    { "id": "F1", "titre": "Rechercher un livre par titre", "difficulte": 5 }
  ]
}
```

**Sauvegarde de partie** (`sauvegarde_partie.json`, carte café) : voir `exemples/sauvegarde_exemple.json`.
Elle contient la `version` du format, le `projet`, la `regle`, les `joueurs`, les `fonctionnalites` (avec les difficultés déjà estimées),
l'`index_courant` de la fonctionnalité en cours (à partir de 0) et le `tour`. Les votes du tour en cours ne sont pas conservés : on revote à la reprise.

## Tests et documentation

```bash
pip install -r requirements.txt
pytest -v
```

À chaque push et pull request sur `main`, GitHub Actions (`.github/workflows/ci.yml`) lance les tests puis génère la documentation
du code avec [pdoc](https://pdoc.dev) : elle est téléchargeable comme artefact `documentation` dans la page du run (onglet *Actions*).
Pour la générer en local : `pip install pdoc` puis `PYTHONPATH=src pdoc capi -o site`.

## Organisation du code

- `src/capi/regles.py` : moteur de règles de validation (sans Flask).
- `src/capi/partie.py` : état de la partie (joueurs, votes, tours, export, sauvegarde), sans Flask.
- `src/capi/backlog.py` : chargement et validation du backlog JSON.
- `src/capi/routes.py` : routes Flask (API JSON et page d'accueil).
- `src/capi/templates/`, `src/capi/static/` : interface (Bootstrap 5).
- `tests/` : tests automatisés. `exemples/` : backlogs et sauvegarde d'exemple.


