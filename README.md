# ProjetMultimedia

# X Scraper - FastAPI (Selenium + BeautifulSoup)

> **But :** rechercher et analyser des posts sur X (anciennement Twitter) sans utiliser l'API officielle et exposer les résultats via une API REST (FastAPI).

---

## Contenu du dépôt
- `app.py` : Application FastAPI exposant l'endpoint `/api/v1/x/posts/search`.
- `scraper.py` : Logique de scraping (Selenium + BeautifulSoup).
- `models.py` : Modèles Pydantic (`PostModel`, `SearchResultsModel`).
- `requirements.txt` : Dépendances.
- `README.md` : Ce document.

---

## Prérequis
1. Python 3.10+ recommandé.
2. Chrome (ou Chromium) installé si tu utilises le WebDriver Chrome.
3. `webdriver_manager` est utilisé pour télécharger automatiquement le driver compatible.
4. Connexion Internet (pour charger les pages X et télécharger ChromeDriver la première fois).

---

## Installation (en local)
```bash
# cloner le repo (ou créer un dossier et copier les fichiers)
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate.bat   # Windows

pip install -r requirements.txt
```

## Lancement de l'API

```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

Par défaut l'API sera accessible à : `http://127.0.0.1:8000`.

La documentation interactive est disponible :

Swagger UI : `http://127.0.0.1:8000/docs`

ReDoc : `http://127.0.0.1:8000/redoc`

## Exemple d'utilisation

Requête HTTP GET :

```bash
GET /api/v1/x/posts/search?q=Tesla&limit=10&headless=true
```
Exemple avec `curl` :

```bash
curl "http://127.0.0.1:8000/api/v1/x/posts/search?q=Tesla&limit=10"
```

Réponse JSON (extrait) :

```json
{
  "query": "Tesla",
  "count": 10,
  "posts": [
    {
      "text": "...",
      "retweets": 12,
      "likes": 45,
      "replies": 3,
      "username": "Elon Musk",
      "handle": "@elonmusk",
      "url": "https://x.com/elonmusk/status/..."
    }
  ]
}
```

## Notes techniques & bonnes pratiques

- **Sélecteurs fragiles** : X change fréquemment ses classes/DOM. Le scraper utilise des heuristiques (`<article>, lang` pour le texte, recherche de `/status/` dans les liens, `aria-label`) pour rester résilient. Si un champ est `null`, adapte les heuristiques dans `scraper.py`.

- **Headless** : Certains sites détectent le mode headless. Si tu obtiens peu de contenu, lance `headless=False` pour déboguer et voir un vrai navigateur.

- **Respect & légalité** : vérifie les conditions d'utilisation de X et la législation applicable avant un usage intensif. Evite des accès massifs / fréquents depuis une même IP.

- **Scalabilité** : Lancer Selenium côté serveur à chaque requête est coûteux. Pour production, envisager :
        - pool de navigateurs réutilisables,

        - cache des résultats,

        - extraction côté worker asynchrone (celui-ci est démo synchronisée avec run_in_executor).

- **Authentification** : Le code privilégie la recherche publique (sans login). Si X requiert un login, il faut ajouter la simulation de connexion via Selenium — fais-le seulement si tu respectes les règles du site.

## Dépannage

- Erreur WebDriver : supprime le cache de `webdriver_manager` ou installe manuellement le driver.

- Sélecteurs cassés : ouvrir `scraper.py` et adapter les heuristiques (recherche d'`article`, `tags` avec `lang`, liens `/status/`).

- Pages vides : essayer sans headless (`headless=false`) pour observer le rendu réel et ajuster temps d'attente (`time.sleep`) si nécessaire.

## Améliorations possibles

- Persister les résultats dans une DB (SQLite, PostgreSQL).

- Ajout d'un cache TTL.

- Extraction média (images/vidéos) et métadonnées temporelles (date de post).

- Authentification et gestion de sessions Selenium pour contenu privé (attention à la légalité).
