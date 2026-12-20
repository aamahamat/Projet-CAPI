# Rétrospective

## Partie A : rétrospective de sprint (séance 3, une demi-page)

### Faits

US prévues | US terminées | Points prévus | Points réalisés (vélocité) |
|---|---|---|---|---|
| US-01, US-02, US-03 | US-01, US-02, US-03 | 16 | 16 |

### Start / Stop / Continue

Chacun écrit **seul 1 idée par colonne**, puis mise en commun.

| Start (commencer à faire) | Stop (arrêter de faire) | Continue (continuer à faire) |
|---|---|---|
| Remplir `AI_LOG.md` au fil de l'eau, à chaque usage de l'IA (nous l'oublions). Ouvrir une PR par US dès le début de la séance. | Perdre du temps sur l'écriture des tests. | La rotation pilote/copilote. La CI qui lance les tests à chaque push. |

### Actions pour le sprint suivant (2 maximum)

| # | Action concrète et vérifiable | Comment saura-t-on qu'elle a été faite ? |
|---|---|---|
| 1 | Ajouter l'entrée d'`AI_LOG.md` dans le même commit que le code produit avec l'IA. | Chaque PR qui touche du code généré contient une modification d'`AI_LOG.md` citant l'US. |
| 2 | Ouvrir une PR (en brouillon) par US avant le premier commit de la fonctionnalité. | La date d'ouverture de la PR précède celle du premier commit `feat(US-xx)`. |

### Réponses aux issues reçues

| Issue (lien) | Notre réponse (traitée, planifiée ou refusée, et pourquoi) |
|---|---|
| Aucune issue reçue à ce jour (onglet Issues du dépôt vide). | Sans objet. |

### Intégration continue

Lien du run de CI (étape « Générer la documentation », artefact `documentation`) : https://github.com/aamahamat/Projet-CAPI/pull/5 

---

## Partie B : rétrospective de fin de projet (séance 4, 3 questions)

### 1. Estimation et réalité (3 US)

| US | Estimation (points) | Temps réel passé | Commentaire |
|---|---|---|---|
| US-01 | 8 | … | … |
| US-02 | 5 | … | … |
| US-03 | 3 | … | … |

Conclusion sur l'estimation en difficulté (2 lignes) : …

### 2. Une pratique

Parmi la programmation par paires, les tests écrits avant le code, l'intégration continue et la revue croisée : **laquelle vous a été la plus utile, laquelle vous a le plus gênés ?** Pourquoi, avec un exemple précis de votre projet (3 lignes) : Les tests ecrits avant le code car ils nous permettaient de confirmer que nous avions bel et bien compris et apprehender le sujet avant de se lancer dans l'implementation.

### 3. L'IA

- Tâches où elle a fait gagner du temps, et tâches où elle en a fait perdre (d'après `AI_LOG.md`) : Workflow planning Poker
- Nombre de propositions rejetées ou corrigées : 3
- Ce que nous ferions différemment : 
