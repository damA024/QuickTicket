# QuickTicket — Adam OUACHRA

## Démarrer

Installer et démarrer Docker Desktop. Dans ce dossier :

```sh
cp .env.example .env
docker compose up -d --build
docker compose ps -a
```

Le site est sur http://127.0.0.1:8080 et la boîte de test sur http://127.0.0.1:8025. Les services doivent être `healthy`, sauf `seed`, qui s'arrête avec `Exited (0)` après avoir créé les concerts.

## Vérifier

Sur le site, passer une commande avec une adresse de test. L'état passe de « en attente » à « billet envoyé ». Ouvrir le mail dans Mailpit : les messages ne sont pas vraiment envoyés.

Pour lancer les contrôles automatiques après le démarrage :

```sh
python3 scripts/smoke.py
```

Le script passe une commande et vérifie aussi le catalogue, les erreurs et les routes internes. Le dossier PDF contient les explications et captures des épreuves E1 à E5.

```sh
docker compose logs seed
docker compose logs worker
docker compose stop worker
docker compose start worker
docker compose up -d --scale worker=3 --no-recreate
```

`docker compose down` supprime les conteneurs en gardant les données. `docker compose down -v` supprime aussi les volumes de ce projet : commandes, catalogue, file et mails.

## Organisation

Le site passe par nginx. Deux API gèrent les concerts et les commandes. Une tâche `seed` initialise les concerts. Le worker prend les commandes dans Redis et envoie les billets à Mailpit. Deux bases PostgreSQL stockent les concerts et les commandes. Les bases et Redis ne sont pas publiés sur le Mac.

Les mots de passe dans `.env.example` servent uniquement à la démonstration. Ne pas envoyer `.env`. L'utilisation de Codex est déclarée dans le dossier PDF, comme demandé par le sujet.
