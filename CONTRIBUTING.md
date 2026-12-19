# Guide de contribution

Merci de votre intérêt pour le projet **Éligibilité Livraison Express** !

Ce document présente les règles à suivre pour contribuer au développement et à l'amélioration du projet.

## 1. Prérequis

Avant de contribuer, assurez-vous d'avoir installé :

- Python 3.13 ou une version compatible.
- Git.
- Les dépendances du projet.
- Docker (facultatif, pour tester l'application dans un conteneur).

## 2. Récupérer le projet

Clonez le dépôt :

```bash
git clone https://github.com/salma-belsany/eligibilite-livraison-express.git
cd eligibilite-livraison-express
```

Installez les dépendances :

```bash
pip install -r requirements.txt
```

## 3. Organisation des branches (GitFlow)

Le projet utilise une organisation GitFlow :

- `main` : version stable du projet.
- `develop` : branche principale de développement.
- `feature/*` : nouvelles fonctionnalités.
- `bugfix/*` : corrections de bugs.
- `hotfix/*` : corrections urgentes sur la version stable.

Pour travailler sur une nouvelle fonctionnalité :

```bash
git switch develop
git pull origin develop
git switch -c feature/nom-fonctionnalite
```

## 4. Règles de développement

Lors d'une contribution :

- Respecter l'organisation existante du projet.
- Utiliser des noms de variables et de fonctions explicites.
- Ajouter des commentaires lorsque cela facilite la compréhension.
- Vérifier que les modifications ne cassent pas les fonctionnalités existantes.
- Ne jamais publier de mots de passe, clés API ou données confidentielles.

## 5. Exécuter les tests

Avant de proposer une modification, lancez les tests :

```bash
python -m pytest -v
```

Toutes les modifications doivent être testées avant d'être proposées.

## 6. Convention des commits

Utilisez des messages de commit clairs et explicites.

Exemples :

```bash
git commit -m "feat: add prediction endpoint"
git commit -m "fix: correct prediction validation"
git commit -m "docs: update README"
git commit -m "test: add API tests"
```

Préfixes recommandés :

- `feat` : nouvelle fonctionnalité.
- `fix` : correction d'un bug.
- `docs` : documentation.
- `test` : ajout ou modification de tests.
- `refactor` : amélioration du code sans changement fonctionnel.

## 7. Proposer une contribution

Une fois les modifications terminées :

```bash
git add .
git commit -m "feat: describe your changes"
git push -u origin feature/nom-fonctionnalite
```

Ensuite, créez une Pull Request sur GitHub vers la branche `develop`.

La Pull Request doit expliquer :

- L'objectif de la modification.
- Les changements effectués.
- Les tests réalisés.

Les modifications sont intégrées après vérification.

Merci de contribuer à l'amélioration du projet !
