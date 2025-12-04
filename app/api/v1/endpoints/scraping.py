# app/api/v1/endpoints/scraping.py

from fastapi import APIRouter, status
from typing import List

from app.schemas.scraping import ScrapeRequest, ScrapeResponse, ScrapeResult, Licitacion
from app.services.factory import get_scraper
from app.services.scrapers.ecofuturo_scraper import ScrapingException

# APIRouter nos permite organizar y prefijar nuestras rutas
router = APIRouter()

@router.post(
    "/scrape",
    response_model=ScrapeResponse,
    summary="Ejecutar el proceso de scraping para sitios específicos",
    status_code=status.HTTP_200_OK,
    responses={
        status.HTTP_400_BAD_REQUEST: {"description": "Error en la solicitud, como un sitio no válido"},
    }
)
def run_scraping(request: ScrapeRequest) -> ScrapeResponse:
    """
    Recibe una lista de claves de sitios, ejecuta el scraper para cada uno,
    y devuelve los resultados de manera individual.
    """
    results: List[ScrapeResult] = []

    for site_key in request.sites:
        try:
            # 1. Obtener el scraper de la fábrica
            scraper = get_scraper(site_key)
            
            # 2. Ejecutar el scraping
            licitaciones: List[Licitacion] = scraper.scrape()
            
            # 3. Construir un resultado exitoso
            result = ScrapeResult(
                site_key=site_key,
                display_name=scraper.display_name,
                status="success",
                item_count=len(licitaciones),
                items=licitaciones
            )
            results.append(result)

        except (ValueError, ScrapingException) as e:
            # 4. Capturar errores (de la fábrica o del scraper) y construir un resultado de error
            error_display_name = "Desconocido"
            try:
                # Intentamos obtener el display_name aunque el scraper falle, para dar más contexto
                scraper_for_name = get_scraper(site_key)
                error_display_name = scraper_for_name.display_name
            except ValueError:
                pass # Mantenemos "Desconocido" si la clave del sitio ni siquiera es válida

            result = ScrapeResult(
                site_key=site_key,
                display_name=error_display_name,
                status="error",
                item_count=0,
                error_message=str(e)
            )
            results.append(result)

    return ScrapeResponse(results=results)