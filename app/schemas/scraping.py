# app/schemas/scraping.py

from pydantic import BaseModel, Field
from typing import List, Optional

# --- Modelos de Datos ---

class Licitacion(BaseModel):
    """
    Representa una única licitación encontrada.
    Este es el modelo de datos fundamental que será devuelto.
    """
    source: str = Field(..., description="Nombre de la fuente de la licitación (ej. 'Banco Ecofuturo')")
    title: str = Field(..., description="El título o descripción de la licitación.")
    link: str = Field(..., description="URL absoluta al detalle o PDF de la licitación.")


# --- Modelos de Request/Response de la API ---

class ScrapeRequest(BaseModel):
    """
    Schema para el cuerpo de la petición POST /scrape.
    Define los sitios que el cliente desea que se scrapeen.
    """
    sites: List[str] = Field(
        ...,
        description="Lista de claves de los sitios a scrapear (ej. ['banco_ecofuturo', 'banco_sol']).",
        min_length=1
    )


class ScrapeResult(BaseModel):
    """
    Representa el resultado del scraping para un único sitio.
    Incluye el estado, los datos encontrados o un mensaje de error.
    """
    site_key: str = Field(..., description="La clave identificadora del sitio (ej. 'banco_ecofuturo').")
    display_name: str = Field(..., description="Nombre legible del sitio.")
    status: str = Field(..., description="Estado de la operación ('success' o 'error').")
    item_count: int = Field(..., description="Número de licitaciones encontradas.")
    items: Optional[List[Licitacion]] = Field(None, description="Lista de licitaciones encontradas si el estado es 'success'.")
    error_message: Optional[str] = Field(None, description="Mensaje de error si el estado es 'error'.")


class ScrapeResponse(BaseModel):
    """
    Schema para la respuesta final de la API.
    Contiene una lista con los resultados de cada sitio solicitado.
    """
    results: List[ScrapeResult]