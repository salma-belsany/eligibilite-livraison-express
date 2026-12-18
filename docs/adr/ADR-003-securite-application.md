# ADR-003 : Sécurité de l'application

- **Statut :** Accepté
- **Date :** 18/12/2026
- **Projet :** Éligibilité Livraison Express

## 1. Contexte

L'application Éligibilité Livraison Express expose un modèle de Machine Learning à travers une API FastAPI.

L'utilisateur transmet des informations concernant une commande afin de déterminer son éligibilité à la livraison express.

L'application doit garantir la fiabilité des données reçues, protéger le modèle et limiter les risques liés aux entrées incorrectes ou malveillantes.

## 2. Décision

Plusieurs mesures de sécurité sont retenues :

### 2.1 Validation des données

- Utilisation de Pydantic pour vérifier les données reçues par l'API.
- Définition de contraintes sur les variables numériques (heure, distance, poids, etc.).
- Vérification des types de données attendus.
- Rejet automatique des requêtes invalides avec une réponse HTTP 422.

### 2.2 Protection du modèle

- Conservation du modèle entraîné dans le dossier `artifacts/`.
- Séparation du modèle et du code de l'application.
- Chargement du modèle depuis un emplacement contrôlé.
- Utilisation de fichiers Joblib provenant uniquement d'une source de confiance.

### 2.3 Gestion des erreurs

- Gestion des exceptions lors de l'exécution des prédictions.
- Retour de codes HTTP adaptés.
- Éviter d'exposer des informations internes sensibles dans les messages d'erreur en production.

### 2.4 Protection des accès

Pour un déploiement en production :
- Mise en place d'une authentification pour les utilisateurs autorisés.
- Utilisation du protocole HTTPS.
- Limitation du nombre de requêtes pour éviter les abus.
- Gestion sécurisée des secrets et des configurations.

## 3. Conséquences positives

- Réduction des erreurs liées aux données incorrectes.
- Meilleure fiabilité de l'API.
- Protection du modèle contre les fichiers non fiables.
- Meilleure maîtrise des accès à l'application.

## 4. Limites et améliorations futures

Certaines protections ne sont pas encore implémentées dans la version actuelle.

Les améliorations envisagées sont :
- Ajouter une authentification.
- Mettre en place HTTPS.
- Ajouter une limitation du nombre de requêtes.
- Renforcer la validation des variables catégorielles.
- Ajouter une journalisation sécurisée des événements.

## 5. Conclusion

La sécurité de l'application repose actuellement principalement sur la validation des entrées avec Pydantic et la gestion des erreurs avec FastAPI.

Des mécanismes supplémentaires seront nécessaires avant une mise en production réelle.
