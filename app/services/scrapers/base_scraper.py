# app/services/scrapers/base_scraper.py

import requests
from abc import ABC, abstractmethod
from typing import List, Dict, Any
from bs4 import BeautifulSoup

from app.schemas.scraping import Licitacion

class ScrapingException(Exception):
    """Excepción personalizada para errores durante el scraping."""
    pass

class BaseScraper(ABC):
    """
    Clase base abstracta para todos los scrapers.
    Define la interfaz común y proporciona métodos de ayuda.
    """
    def __init__(self, site_key: str, config: Dict[str, Any]):
        self.site_key = site_key
        self.display_name = config.get("display_name", site_key)
        self.url = config["url"]
        self.base_url = config.get("base_url", self.url)
        self.verify_ssl = config.get("verify_ssl", True)
        self.selectors = {
            "item": config["item_selector"],
            "title": config["title_selector"],
            "link": config["link_selector"],
        }

    def _get_soup(self) -> BeautifulSoup:
        """
        Método de ayuda para obtener y analizar el contenido de la URL.
        Encapsula la lógica de requests y el manejo de errores de conexión.
        """
        try:
            response = requests.get(self.url, timeout=15, verify=self.verify_ssl)
            response.raise_for_status()  # Lanza un error para respuestas 4xx/5xx
            return BeautifulSoup(response.text, 'html.parser')
        except requests.exceptions.RequestException as e:
            # Lanza nuestra excepción personalizada con un mensaje claro
            raise ScrapingException(f"Error al obtener la página de {self.display_name}: {e}")

    @abstractmethod
    def scrape(self) -> List[Licitacion]:
        """
        El método principal que realiza el scraping.
        Las subclases deben implementar la lógica de *extracción* de datos
        a partir de un objeto BeautifulSoup.
        """
        pass