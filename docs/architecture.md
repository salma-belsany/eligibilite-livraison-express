# Architecture du projet – Éligibilité Livraison Express

## 1. Présentation générale

Le projet Éligibilité Livraison Express est une API REST développée avec FastAPI.

Elle utilise un modèle de Machine Learning entraîné au préalable afin de déterminer si une commande est éligible à la livraison express.

Le modèle est sauvegardé sous forme d'un artefact et chargé par l'application lors de son initialisation. Il n'est pas réentraîné à chaque prédiction.

L'application est conteneurisée avec Docker afin de garantir un environnement d'exécution reproductible.

## 2. Schéma d'architecture

```mermaid
flowchart TD
    A["Client / Utilisateur"] -->|"Requête HTTP"| B["Docker - Conteneur"]
    B --> C["Uvicorn - Serveur ASGI"]
    C --> D["API FastAPI"]

    E["Artefacts ML<br/>artifacts/"] --> F["express_delivery_model.joblib"]
    E --> G["features.json"]
    F --> H["Chargement du modèle"]
    G --> H
    H --> D

    D --> I["Validation des données<br/>Pydantic"]
    I --> J["Service de prédiction"]
    J --> K["Préparation des données<br/>Pandas DataFrame"]
    K --> L["Modèle Logistic Regression"]
    L --> M["Calcul de la probabilité"]
    M --> N["Seuil de décision : 0.5"]
    N --> O["Réponse JSON<br/>oui / non + probabilité"]
    O --> A
```

## 3. Description des composants

| Composant | Rôle |
|---|---|
| Client | Envoie les caractéristiques d'une commande à l'API. |
| Docker | Conteneurise l'application et ses dépendances. |
| Uvicorn | Exécute le serveur ASGI de l'application. |
| FastAPI | Expose les endpoints HTTP et gère les requêtes. |
| Pydantic | Vérifie et valide les données reçues. |
| Service de prédiction | Coordonne la préparation des données et la prédiction. |
| Pandas | Transforme les données en DataFrame. |
| Joblib | Permet de charger le modèle sauvegardé. |
| features.json | Contient les informations nécessaires sur les variables du modèle. |
| Logistic Regression | Calcule la probabilité d'éligibilité à la livraison express. |

## 4. Fonctionnement d'une prédiction

1. Le client envoie les informations d'une commande à l'endpoint `/predict`.
2. L'API valide les données reçues avec Pydantic.
3. Le service de prédiction prépare les variables dans un DataFrame Pandas.
4. Le modèle de Machine Learning sauvegardé effectue la prédiction.
5. Une probabilité d'éligibilité est calculée.
6. Si la probabilité est supérieure ou égale à 0,5, la commande est considérée comme éligible.
7. L'API retourne une réponse JSON contenant la version du modèle, la décision et la probabilité.

## 5. Endpoints disponibles

| Endpoint | Méthode | Description |
|---|---|---|
| `/` | GET | Présentation de l'API. |
| `/health` | GET | Vérification de l'état de santé de l'API. |
| `/predict` | POST | Prédiction de l'éligibilité d'une commande. |

## 6. Organisation du projet

| Dossier / Fichier | Description |
|---|---|
| `app/` | Code source de l'API FastAPI. |
| `app/main.py` | Point d'entrée de l'application. |
| `app/schemas.py` | Schémas et validation des données. |
| `app/services/prediction.py` | Logique de prédiction. |
| `artifacts/` | Modèle entraîné et fichiers associés. |
| `tests/` | Tests unitaires et tests de l'API. |
| `docs/adr/` | Décisions d'architecture (ADR). |
| `Dockerfile` | Instructions de construction de l'image Docker. |
| `requirements.txt` | Dépendances Python du projet. |

## 7. Déploiement

L'application est conteneurisée avec Docker. Le conteneur exécute le serveur Uvicorn qui expose l'API FastAPI sur le port 8000.

La construction de l'image Docker et l'exécution du conteneur ont été réalisées dans le cadre du projet.

L'automatisation des tests, de la construction de l'image et de sa publication dans GitHub Container Registry (GHCR) sera mise en place dans une prochaine étape avec GitHub Actions.