# app/services/scrapers/ecofuturo_scraper.py

from typing import List
from urllib.parse import urljoin

from app.schemas.scraping import Licitacion
from .base_scraper import BaseScraper, ScrapingException # Importamos desde la base

class EcofuturoScraper(BaseScraper):
    """
    Implementación del scraper para el sitio del Banco Ecofuturo.
    """
    def scrape(self) -> List[Licitacion]:
        # 1. Obtener el 'soup' desde el método de la clase base
        soup = self._get_soup()
        
        licitaciones_encontradas = []
        items = soup.select(self.selectors["item"])
        
        if not items:
            raise ScrapingException(f"No se encontraron items en {self.display_name}. El selector '{self.selectors['item']}' puede ser inválido o la página cambió.")

        for item in items:
            title_element = item.select_one(self.selectors["title"])
            link_element = item.select_one(self.selectors["link"])

            if title_element and link_element:
                title = title_element.get_text(strip=True)
                relative_link = link_element.get('href')
                
                if not relative_link:
                    continue

                absolute_link = urljoin(self.base_url, relative_link)
                
                licitacion_obj = Licitacion(
                    source=self.display_name,
                    title=title,
                    link=absolute_link
                )
                licitaciones_encontradas.append(licitacion_obj)

        return licitaciones_encontradas