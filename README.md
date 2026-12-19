# Éligibilité Livraison Express

## Présentation du projet

Ce projet consiste à développer une application de Machine Learning permettant de prédire si une commande est éligible à la livraison express.

L'application utilise un modèle de régression logistique entraîné à partir de caractéristiques liées à la commande, au stock, à la livraison et aux conditions météorologiques.

Le modèle est exposé sous forme d'une API REST développée avec FastAPI et peut être exécuté dans un conteneur Docker.

## Objectifs

- Prédire l'éligibilité d'une commande à la livraison express.
- Exposer le modèle via une API REST.
- Valider les données entrantes.
- Tester l'application automatiquement.
- Conteneuriser l'application avec Docker.
- Mettre en place une démarche de collaboration et d'intégration continue.

## Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python 3.13 | Langage principal |
| Pandas | Manipulation des données |
| Scikit-learn | Machine Learning |
| FastAPI | Développement de l'API |
| Pydantic | Validation des données |
| MLflow | Suivi des expériences |
| Joblib | Chargement du modèle |
| Pytest | Tests automatisés |
| Docker | Conteneurisation |
| Git / GitHub | Gestion de versions et collaboration |

## Architecture du projet

```text
eligibilite-livraison-express/
│
├── app/
│   ├── services/
│   │   └── prediction.py
│   ├── main.py
│   └── schemas.py
│
├── artifacts/
│   ├── express_delivery_model.joblib
│   ├── features.json
│   ├── metrics.json
│   └── batch_predictions.csv
│
├── docs/
│   └── adr/
│
├── notebooks/
├── tests/
│   ├── test_api.py
│   └── test_prediction.py
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md
```

## Installation en local

### 1. Cloner le projet

```bash
git clone https://github.com/salma-belsany/eligibilite-livraison-express.git
cd eligibilite-livraison-express
```

### 2. Créer un environnement virtuel

```bash
python -m venv .venv
```

Activation sous Windows :

```powershell
.venv\Scripts\activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Lancer l'API

```bash
python -m uvicorn app.main:app --reload
```

L'API est accessible à l'adresse :

http://localhost:8000

Documentation interactive Swagger :

http://localhost:8000/docs

## Utilisation de l'API

### Endpoints disponibles

| Méthode | Endpoint | Description |
|---|---|---|
| GET | `/` | Accueil de l'API |
| GET | `/health` | Vérification de l'état de l'API |
| POST | `/predict` | Prédiction de l'éligibilité |

### Exemple de prédiction

Requête POST `/predict` :

```json
{
  "hour": 14,
  "day_of_week": 2,
  "weekend": 0,
  "distance_km": 5.2,
  "order_value_eur": 45.0,
  "weight_kg": 2.5,
  "stock_available": 1,
  "preparation_time_min": 10,
  "carrier_capacity": 20,
  "weather": "sunny",
  "delivery_zone": "urban",
  "customer_type": "regular"
}
```

Exemple de réponse :

```json
{
  "model_version": "1.0.0",
  "prediction": "oui",
  "probability": 0.85
}
```

La probabilité représente le score estimé par le modèle pour la classe positive. Elle ne constitue pas une garantie de livraison.

## Tests

Pour exécuter les tests automatisés :

```bash
pytest -v
```

Les tests couvrent notamment :
- Le fonctionnement du service de prédiction.
- La structure des données utilisées.
- Les endpoints de l'API.
- La validation des entrées.

## Exécution avec Docker

### Construire l'image

```bash
docker build -t livraison-express:1.0 .
```

### Lancer le conteneur

```bash
docker run -d -p 8000:8000 --name livraison-express-container livraison-express:1.0
```

### Arrêter le conteneur

```bash
docker stop livraison-express-container
```

### Supprimer le conteneur

```bash
docker rm livraison-express-container
```

## Gestion des branches Git

Le projet utilise une organisation inspirée de GitFlow :

- `main` : versions stables.
- `develop` : branche principale de développement.
- `feature/*` : développement de nouvelles fonctionnalités.
- `release/*` : préparation des versions.
- `hotfix/*` : corrections urgentes.

## Documentation complémentaire

Les décisions techniques du projet sont documentées dans `docs/adr/`.

## Auteur

Projet académique réalisé dans le cadre du Master Data et Intelligence Artificielle – YNOV.