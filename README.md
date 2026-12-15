# TP — Intégration continue et analyse de qualité du code avec SonarQube

## Présentation

Ce TP consiste à mettre en place un pipeline d'intégration continue (CI) pour une application Python à l'aide de GitHub Actions.

Le pipeline automatise l'exécution des tests unitaires, la mesure de la couverture du code et l'analyse de sa qualité avec SonarQube Cloud.

## Application développée

L'application est organisée autour de deux modules :

| Module | Fonctionnalités |
|---|---|
| `calculator.py` | Opérations arithmétiques : addition, soustraction, multiplication et division. |
| `reporting.py` | Calcul des frais de livraison, gestion des remises de fidélité et génération de résumés de commande. |

## Tests automatisés

Les tests sont développés avec **pytest** et couvrent les fonctionnalités des deux modules.

Le projet utilise :
- **pytest** pour l'exécution des tests unitaires.
- **pytest.mark.parametrize** pour tester plusieurs scénarios.
- **pytest-cov** pour mesurer la couverture du code et générer un rapport XML.

## Pipeline CI avec GitHub Actions

Le workflow GitHub Actions est déclenché lors des `push` et des `pull_request` sur la branche `main`.

Il automatise les étapes suivantes :

1. Récupération du code source.
2. Configuration de Python 3.11.
3. Installation des dépendances.
4. Exécution des tests automatisés et génération du rapport de couverture.
5. Analyse de la qualité du code avec SonarQube Cloud.
6. Vérification du Quality Gate SonarQube.

## Analyse de qualité avec SonarQube

**SonarQube Cloud** est utilisé pour analyser la qualité et la maintenabilité du code source.

La configuration permet notamment :
- L'analyse du dossier `src/`.
- La prise en compte du rapport de couverture `coverage.xml`.
- L'attente du résultat du Quality Gate avant de terminer le workflow.

## Technologies utilisées

- **Langage :** Python 3.11
- **Tests :** pytest, pytest-cov
- **Intégration continue :** GitHub Actions
- **Analyse de qualité :** SonarQube Cloud
- **Gestion de versions :** Git, GitHub

## Cadre académique

**Établissement :** ENIAD  
**Cours :** DevOps / MLOps  
**Encadrant :** M. Ali El Habchi  
**Année universitaire :** 2026–2027
