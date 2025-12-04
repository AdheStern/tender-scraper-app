# app/core/config.py

from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    """
    Clase que gestiona la configuración de la aplicación.
    Lee las variables de entorno desde un archivo .env.
    """
    
    # Configuración del servidor
    APP_PORT: int = 8008
    APP_HOST: str = "0.0.0.0"
    
    # Configuración de la aplicación
    LOG_LEVEL: str = "info"
    
    # Pydantic V2 necesita esta clase para configurar la fuente de las variables
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding='utf-8')


# --- Singleton Pattern ---
# La siguiente función utiliza un caché para asegurar que la clase Settings
# se instancie una sola vez, evitando leer el archivo .env repetidamente.
# Esta función será nuestro "inyector" de configuración en el resto de la app.
@lru_cache
def get_settings() -> Settings:
    """Retorna una instancia única de la configuración."""
    return Settings()

# Para poder importar la instancia directamente si se prefiere
settings = get_settings()