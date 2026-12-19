# ADR-002 : Choix de la plateforme

- **Statut :** Accepté
- **Date :** 18/12/2026
- **Projet :** Éligibilité Livraison Express

## 1. Contexte

Le projet Éligibilité Livraison Express consiste à développer une application de Machine Learning permettant de prédire si une commande est éligible à la livraison express.

L'application utilise :
- Python pour le développement.
- Scikit-learn pour le modèle de Machine Learning.
- MLflow pour le suivi des expériences.
- FastAPI pour exposer le modèle sous forme d'API REST.
- Joblib pour sauvegarder et charger le modèle.
- Docker pour conteneuriser l'application.

Il est nécessaire de choisir une plateforme permettant de développer, tester et exécuter l'application, tout en facilitant un éventuel déploiement futur.

## 2. Options étudiées

Trois possibilités ont été envisagées.

### Option 1 : Plateforme locale

Exécution de l'application directement sur une machine locale.

**Avantages :**
- Installation simple.
- Aucun coût d'hébergement supplémentaire.
- Facilité de développement et de test.
- Contrôle de l'environnement Python.

**Inconvénients :**
- Application accessible uniquement depuis la machine ou le réseau configuré.
- Disponibilité dépendante de la machine.
- Pas de mise à l'échelle automatique.

### Option 2 : Infrastructure On-premise

Hébergement de l'application sur les serveurs d'une entreprise.

**Avantages :**
- Contrôle de l'infrastructure et des données.
- Possibilité d'intégration au système d'information interne.
- Maîtrise des accès.

**Inconvénients :**
- Nécessite une infrastructure dédiée.
- Maintenance et administration des serveurs.
- Déploiement plus complexe.

### Option 3 : Cloud

Hébergement de l'application sur une plateforme telle qu'AWS, Azure ou Google Cloud.

**Avantages :**
- Accessibilité à distance.
- Possibilité de mise à l'échelle.
- Services managés disponibles.

**Inconvénients :**
- Coûts potentiels d'hébergement.
- Gestion des accès et de la sécurité.
- Dépendance à un fournisseur Cloud.

## 3. Décision retenue

La plateforme locale est retenue pour la phase actuelle du projet.

L'application est développée et testée localement avec Python, FastAPI et Uvicorn.

Docker est utilisé pour conteneuriser l'application afin de garantir un environnement d'exécution reproductible et de faciliter son déploiement sur d'autres environnements.

Cette approche permet de limiter les coûts tout en préparant une éventuelle migration vers une infrastructure On-premise ou Cloud.

## 4. Conséquences

**Conséquences positives :**
- Développement simplifié.
- Tests rapides.
- Maîtrise des dépendances.
- Aucun coût d'hébergement pour la phase locale.
- Environnement reproductible grâce à Docker.

**Limites :**
- Disponibilité limitée à l'environnement d'exécution.
- Pas de mise à disposition permanente auprès des utilisateurs externes.
- Mise à l'échelle non prévue à ce stade.

## 5. Évolutions possibles

Un déploiement On-premise ou Cloud pourra être étudié dans une prochaine version selon les besoins du projet, les contraintes de sécurité, les ressources disponibles et le budget.