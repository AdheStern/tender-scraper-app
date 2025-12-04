# app/main.py

from fastapi import FastAPI
from app.core.config import settings
from app.api.v1.endpoints import scraping
from app.schemas.msg import Msg

# --- Creación de la Instancia de la App ---
app = FastAPI(
    title="Microservicio de Scraping de Licitaciones",
    description="Una API para extraer información de licitaciones de diferentes sitios web, construida con FastAPI y Docker.",
    version="1.0.0",
    # Puedes añadir más metadatos aquí
)

# --- Inclusión de Routers ---
# Aquí es donde conectamos los endpoints que definimos en otros archivos.
# El prefijo asegura que todas las rutas de este router empiecen con /api/v1
app.include_router(
    scraping.router,
    prefix="/api/v1",
    tags=["Scraping"] # 'tags' agrupa los endpoints en la documentación de Swagger
)


# --- Endpoint Raíz ---
# Es útil tener un endpoint raíz para verificar rápidamente que el servicio está activo.
@app.get("/", response_model=Msg, tags=["Root"])
def read_root():
    """Endpoint de bienvenida."""
    return {"detail": "Bienvenido al Microservicio de Scraping de Licitaciones. Visita /docs para la documentación de la API."}