# models.py
"""
Définition des modèles de données pour le projet multimédia.
Utilise Pydantic pour garantir une structure propre et validée.
"""

from pydantic import BaseModel


class ScrapeRequest(BaseModel):
    """
    Modèle représentant une demande de scraping.
    """
    url: str


class ScrapeResponse(BaseModel):
    """
    Modèle représentant la réponse retournée par le scraping.
    """
    url: str
    title: str
    content: str
