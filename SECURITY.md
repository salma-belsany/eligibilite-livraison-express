# Politique de sécurité

## Versions prises en charge

Les versions suivantes du projet bénéficient d'une attention particulière concernant les problèmes de sécurité :

| Version | Prise en charge |
|---|---|
| 1.0.x | Oui |
| Versions antérieures | Non |

## Signaler une vulnérabilité

Si vous découvrez une faille de sécurité dans le projet Éligibilité Livraison Express, merci de la signaler de manière responsable.

Pour signaler une vulnérabilité :

1. Ne publiez pas les détails de la faille dans une issue GitHub publique.
2. Contactez la responsable du projet via un message privé sur GitHub.
3. Fournissez une description du problème, les étapes permettant de le reproduire et, si possible, une proposition de correction.

Les signalements seront examinés dans la mesure des disponibilités de la responsable du projet.

## Bonnes pratiques de sécurité

Les contributeurs doivent respecter les règles suivantes :

- Ne jamais publier de mots de passe, clés API ou jetons d'accès dans le dépôt.
- Utiliser des variables d'environnement pour gérer les informations sensibles.
- Ne pas intégrer de fichiers `.env` dans l'image Docker.
- Vérifier les dépendances utilisées par le projet.
- Ne pas exposer inutilement les ports et services.
- Ne pas publier de données personnelles ou confidentielles.

## Limites

Ce projet est développé dans un cadre académique. Il ne bénéficie pas d'un service de support de sécurité garanti ni d'un délai de correction contractuel.