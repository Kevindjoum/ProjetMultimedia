# main.py
"""
Script principal pour tester le scraper sans utiliser d'API.
Ce fichier peut être exécuté directement avec :  python main.py
"""

import asyncio
from models import ScrapeRequest, ScrapeResponse
from scraper import scrape_page


async def run_scraper():
    """
    Fonction principale asynchrone exécutant un scraping complet.
    """

    # Exemple : URL à scraper (tu peux modifier)
    req = ScrapeRequest(url="https://curiosity-lab.onrender.com/")

    print(f"Lancement du scraping sur : {req.url}\n")

    # Appel de la fonction de scraping
    raw_result = await scrape_page(req.url)

    # Conversion en modèle ScrapeResponse pour structurer proprement la sortie
    result = ScrapeResponse(
        url=req.url,
        title=raw_result.get("title", ""),
        content=raw_result.get("content", "")
    )

    print("---- RÉSULTAT DU SCRAPING ----\n")
    print(f"URL : {result.url}")
    print(f"Titre : {result.title}\n")
    print("Contenu extrait :\n")
    print(result.content[:1000])  # Affiche seulement 1000 caractères


if __name__ == "__main__":
    # Exécution propre d’une fonction async
    asyncio.run(run_scraper())
