# scraper.py
"""
Scraper asynchrone pour extraire du contenu HTML depuis une URL.
Aucune API, aucune dépendance serveur.
"""

import httpx
from bs4 import BeautifulSoup


async def scrape_page(url: str) -> dict:
    """
    Fonction de scraping d'une page web.
    - Télécharge la page en mode asynchrone (httpx.AsyncClient)
    - Analyse le HTML avec BeautifulSoup
    - Retourne le titre et le contenu textuel brut

    Aucun asyncio.run() ici !
    Cette fonction est faite pour être appelée depuis main.py ou un futur endpoint API.
    """

    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        html = response.text

    soup = BeautifulSoup(html, "html.parser")

    return {
        "title": soup.title.string if soup.title else "Sans titre",
        "content": soup.get_text(separator="\n").strip()
    }
