# ADR-004 — Choix de la base de données

- **Statut :** Accepté
- **Date :** 22/12/2026
- **Décision :** PostgreSQL

## 1. Contexte

Le projet Éligibilité Livraison Express utilise un modèle de Machine Learning pour prédire l'éligibilité des commandes à la livraison express.

Afin de centraliser les données des commandes et de faciliter leur exploitation, une base de données doit être intégrée à l'application.

Deux solutions sont étudiées : PostgreSQL et MongoDB.

## 2. Solutions étudiées

### PostgreSQL

PostgreSQL est un système de gestion de base de données relationnelle. Il stocke les données sous forme de tables structurées et permet d'effectuer des requêtes SQL.

### MongoDB

MongoDB est un système de gestion de base de données NoSQL. Il stocke les données sous forme de documents BSON, adaptés aux structures flexibles.

## 3. Critères de comparaison

| Critère | PostgreSQL | MongoDB |
|---|---|---|
| Type | Relationnel | NoSQL |
| Stockage | Tables | Documents |
| Données structurées | Très adapté | Possible |
| Requêtes | SQL | Langage de requêtes MongoDB |
| Intégration Python | Oui | Oui |
| Support Docker | Oui | Oui |
| Relations entre données | Relations et clés étrangères | Références et documents imbriqués |

## 4. Décision

PostgreSQL est retenu pour le projet Éligibilité Livraison Express.

Les commandes de livraison possèdent des caractéristiques structurées, comme l'identifiant, le poids, la destination et les informations de livraison. Une base relationnelle est donc adaptée à leur stockage et à leur exploitation.

PostgreSQL facilitera également l'extraction des données nécessaires à l'entraînement et à l'évaluation du modèle de Machine Learning.

## 5. Conséquences

### Avantages
- Stockage structuré des commandes.
- Cohérence des données grâce aux contraintes relationnelles.
- Requêtes SQL pour extraire et analyser les données.
- Intégration avec Python et FastAPI.
- Déploiement simplifié avec Docker.

### Inconvénients
- Nécessité de définir un schéma de données.
- Gestion des migrations en cas d'évolution du modèle de données.
- Configuration et sécurisation des connexions à la base.

## 6. Architecture envisagée

L'application communiquera avec PostgreSQL à travers une couche `OrderRepository`.

Cette couche isolera les opérations d'accès aux données du reste de l'application.

Les données récupérées pourront être utilisées pour alimenter les traitements de préparation, l'entraînement du modèle et les prédictions.

## 7. Conclusion

PostgreSQL constitue le choix retenu pour centraliser les commandes et faciliter leur exploitation dans le projet Éligibilité Livraison Express.