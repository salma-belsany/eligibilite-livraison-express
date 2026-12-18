# ADR-002 : Stratégie de déploiement

- **Statut :** Accepté
- **Date :** 18/12/2026
- **Projet :** Éligibilité Livraison Express

## 1. Contexte

Le projet Éligibilité Livraison Express utilise un modèle de Machine Learning entraîné avec Scikit-learn.

L'objectif est de rendre ce modèle accessible à travers une API REST afin de permettre à d'autres applications d'envoyer des informations sur une commande et de recevoir une prédiction.

Une stratégie de déploiement simple, reproductible et facile à maintenir est nécessaire.

## 2. Options étudiées

### Option 1 : Exécution directe avec Python

L'application est lancée directement depuis l'environnement Python avec Uvicorn.

**Avantages :**
- Mise en place simple.
- Configuration rapide.
- Adaptée au développement local.

**Inconvénients :**
- Dépendance à l'environnement Python de la machine.
- Reproductibilité limitée entre différents environnements.

### Option 2 : Conteneurisation avec Docker

L'application est intégrée dans un conteneur Docker contenant les dépendances nécessaires.

**Avantages :**
- Environnement reproductible.
- Déploiement simplifié.
- Isolation de l'application.
- Facilité de transfert vers un autre environnement.

**Inconvénients :**
- Nécessite Docker.
- Configuration initiale supplémentaire.

### Option 3 : Déploiement sur une plateforme Cloud

L'application est hébergée sur un service Cloud.

**Avantages :**
- Accessibilité à distance.
- Possibilité de mise à l'échelle.
- Disponibilité de services managés.

**Inconvénients :**
- Coûts potentiels.
- Configuration plus complexe.
- Gestion supplémentaire de la sécurité.

## 3. Décision retenue

La stratégie retenue consiste à utiliser Docker pour conteneuriser l'application FastAPI.

L'application pourra ainsi être exécutée dans un environnement isolé contenant Python, les bibliothèques nécessaires et les fichiers du modèle.

Cette approche permettra de faciliter la reproductibilité et de préparer un futur déploiement sur une infrastructure On-premise ou Cloud.

## 4. Conséquences

**Conséquences positives :**
- Environnement d'exécution standardisé.
- Déploiement plus reproductible.
- Meilleure portabilité.
- Séparation entre l'environnement de développement et celui d'exécution.

**Contraintes :**
- Création et maintenance d'un Dockerfile.
- Gestion des dépendances.
- Gestion des fichiers nécessaires au modèle.

## 5. Évolutions possibles

Une évolution vers un déploiement On-premise ou Cloud pourra être envisagée selon les besoins futurs.

Une intégration dans une chaîne CI/CD pourra également automatiser les tests, la construction de l'image Docker et le déploiement.