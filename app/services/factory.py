# app/services/factory.py

import json
from pathlib import Path
from typing import Dict, Any, Type

from app.services.scrapers.base_scraper import BaseScraper
from app.services.scrapers.ecofuturo_scraper import EcofuturoScraper
from app.services.scrapers.bancosol_scraper import BancoSolScraper 

# --- Registro Central de Scrapers ---
# Este diccionario mapea la clave del sitio (de sites.json) a la clase de scraper correspondiente.
SCRAPER_REGISTRY: Dict[str, Type[BaseScraper]] = {
    "banco_ecofuturo": EcofuturoScraper,
    "banco_sol": BancoSolScraper,
}

# --- Lógica para cargar la configuración ---
# Es mejor que la configuración se cargue una sola vez y se mantenga en memoria.
def load_sites_config() -> Dict[str, Any]:
    """Carga la configuración de los sitios desde el archivo JSON."""
    config_path = Path(__file__).parent.parent.parent / "config" / "sites.json"
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        # En un escenario real, aquí podrías loggear un error crítico.
        raise RuntimeError("El archivo de configuración 'config/sites.json' no fue encontrado.")
    except json.JSONDecodeError:
        raise RuntimeError("El archivo 'config/sites.json' contiene un JSON inválido.")

# Cargamos la configuración una vez al iniciar la aplicación.
SITES_CONFIG = load_sites_config()


# --- La Fábrica ---
def get_scraper(site_key: str) -> BaseScraper:
    """
    Fábrica que crea y devuelve una instancia de scraper para un sitio específico.

    Args:
        site_key (str): La clave del sitio para el cual se necesita un scraper.

    Returns:
        BaseScraper: Una instancia del scraper correspondiente.

    Raises:
        ValueError: Si no se encuentra un scraper o una configuración para el site_key dado.
    """
    # 1. Buscar la clase del scraper en nuestro registro
    scraper_class = SCRAPER_REGISTRY.get(site_key)
    if not scraper_class:
        raise ValueError(f"No hay un scraper registrado para la clave de sitio: '{site_key}'")

    # 2. Obtener la configuración específica para ese sitio
    site_config = SITES_CONFIG.get(site_key)
    if not site_config:
        raise ValueError(f"No se encontró configuración para la clave de sitio: '{site_key}' en sites.json")

    # 3. Crear y devolver una instancia del scraper, pasándole su configuración
    return scraper_class(site_key=site_key, config=site_config)