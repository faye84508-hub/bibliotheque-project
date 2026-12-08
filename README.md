# API de gestion de bibliothèque

API REST développée avec **Django** et **Django REST Framework** pour gérer un catalogue de bibliothèque et les profils des lecteurs.

## Fonctionnalités présentes dans le code

- Gestion des auteurs.
- Gestion des livres avec titre, ISBN, année de publication et catégorie.
- Gestion des tags associés aux livres.
- Consultation et mise à jour du profil du lecteur authentifié.
- Gestion des livres favoris.
- Opération d'emprunt d'un livre avec vérification de sa disponibilité.
- Authentification JWT (obtention et renouvellement des jetons).
- Filtrage des ressources avec Django Filter.

## Technologies

- Python
- Django
- Django REST Framework
- Simple JWT
- Django Filter
- SQLite en configuration locale, avec prise en charge d'une URL de base de données via `dj-database-url`
- Gunicorn pour le serveur WSGI

## Installation locale

1. Cloner le dépôt :
   ```bash
   git clone https://github.com/faye84508-hub/bibliotheque-project.git
   cd bibliotheque-project
   ```
2. Créer et activer un environnement virtuel :
   ```bash
   python -m venv venv
   ```
   Sous Windows :
   ```bash
   venv\\Scripts\\activate
   ```
3. Installer les dépendances :
   ```bash
   pip install -r requirements.txt
   ```
4. Configurer les variables d'environnement nécessaires, puis exécuter :
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
5. L'API est disponible localement à l'adresse http://127.0.0.1:8000/api/.

## Principales routes

| Route | Rôle |
|---|---|
| `/api/auteurs/` | Gestion des auteurs |
| `/api/livres/` | Gestion des livres |
| `/api/tags/` | Gestion des tags |
| `/api/profil/` | Consultation et mise à jour du profil |
| `/api/profil/favoris/` | Gestion des favoris |
| `/api/token/` | Obtention d'un jeton JWT |
| `/api/token/refresh/` | Renouvellement d'un jeton JWT |

Les méthodes HTTP autorisées et les permissions dépendent des vues et de la configuration DRF du projet.

## Configuration et sécurité

Ne publiez jamais de mot de passe, de clé secrète ou de donnée personnelle. Utilisez des variables d'environnement pour les paramètres sensibles. Avant toute mise en production, vérifiez notamment les permissions, les paramètres CORS et les routes d'administration.

## Auteur

Thérèse D. Faye
