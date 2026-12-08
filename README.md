# API de gestion de bibliothèque

API REST conçue avec Django et Django REST Framework pour organiser un catalogue de bibliothèque et les interactions des lecteurs.

## Fonctionnalités documentées

- Gestion des auteurs et des livres.
- Organisation des livres par catégories et tags.
- Consultation et mise à jour du profil du lecteur authentifié.
- Gestion des favoris.
- Emprunt d'un livre avec contrôle de disponibilité.
- Authentification JWT (obtention et renouvellement de jetons).
- Filtrage des ressources avec Django Filter.

## Technologies

- Python · Django · Django REST Framework
- Simple JWT · Django Filter
- SQLite pour le développement local
- Configuration de base de données par URL via `dj-database-url`
- Gunicorn pour le serveur WSGI

## Prérequis

Python compatible avec les versions indiquées dans `requirements.txt`, pip et Git.

## Installation

```bash
git clone https://github.com/faye84508-hub/bibliotheque-project.git
cd bibliotheque-project
python -m venv .venv
```

Activation sous Windows :

```powershell
.\.venv\Scripts\Activate.ps1
```

Activation sous Linux/macOS :

```bash
source .venv/bin/activate
```

Installer les dépendances et initialiser la base :

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

API locale : `http://127.0.0.1:8000/api/`

## Routes principales

| Route | Usage |
|---|---|
| `/api/auteurs/` | Ressources auteurs |
| `/api/livres/` | Ressources livres |
| `/api/tags/` | Tags des livres |
| `/api/profil/` | Profil du lecteur |
| `/api/profil/favoris/` | Favoris du lecteur |
| `/api/token/` | Obtention du JWT |
| `/api/token/refresh/` | Renouvellement du JWT |

Les méthodes HTTP et permissions exactes sont définies par les vues et la configuration DRF du projet.

## Sécurité et configuration

- Utiliser une clé Django forte fournie par variable d'environnement.
- Ne pas committer de fichier `.env`, base locale ou jeton.
- Vérifier les permissions, CORS, hôtes autorisés et paramètres HTTPS avant le déploiement.
- Utiliser des comptes de test et des données fictives pour les démonstrations.

## Tests et vérifications

```bash
python manage.py check
python manage.py test
```

## Auteur

**Thérèse Dibor Faye** · [GitHub](https://github.com/faye84508-hub)
