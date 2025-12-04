# 🚀 Microservicio de Scraping de Licitaciones

Este microservicio proporciona una API RESTful para realizar scraping de información sobre licitaciones de diversas fuentes web. Está construido con FastAPI, empaquetado con Docker, y sigue una arquitectura limpia y escalable para garantizar su portabilidad y facilidad de mantenimiento.

## 🏛️ Arquitectura

El proyecto sigue una arquitectura de software desacoplada, inspirada en los principios SOLID y el patrón de diseño Factory para permitir una fácil extensión.

- **/app/api**: Define los endpoints de la API (rutas, validación de entrada/salida).
- **/app/schemas**: Contiene los modelos de datos Pydantic que actúan como "contratos" de la API.
- **/app/services**: Encapsula la lógica de negocio. La API delega las tareas a esta capa.
- **/app/services/scrapers**: Implementaciones específicas para cada sitio web, heredando de una clase base común.
- **/app/core**: Configuración central de la aplicación (carga de variables de entorno).
- **/config**: Archivos de configuración externos, como la lista de sitios a scrapear.

## 🛠️ Tech Stack

- **Lenguaje**: Python 3.11
- **Framework API**: FastAPI
- **Servidor ASGI**: Uvicorn
- **Contenerización**: Docker & Docker Compose
- **Librerías de Scraping**: Requests & BeautifulSoup4
- **Validación y Configuración**: Pydantic & Pydantic-Settings

## ⚙️ Instalación y Ejecución

Sigue estos pasos para levantar el servicio en tu entorno local.

### Prerrequisitos

- Tener [Docker](https://www.docker.com/products/docker-desktop/) instalado y en ejecución.

### Pasos

1.  **Clonar el repositorio**

    ```sh
    git clone <url-del-repositorio>
    cd scraper_service
    ```

2.  **Crear el archivo de entorno (`.env`)**
    Crea un archivo llamado `.env` en la raíz del proyecto. Puedes copiar `.env.example` si existe, o crearlo desde cero con el siguiente contenido:

    ```ini
    # .env
    APP_PORT=8008
    APP_HOST=0.0.0.0
    LOG_LEVEL=info
    ```

    Puedes personalizar el `APP_PORT` si el `8008` ya está en uso en tu máquina.

3.  **Construir y ejecutar con Docker Compose**
    Este comando construirá la imagen de Docker y iniciará el contenedor en modo "detached" (segundo plano).
    ```sh
    docker-compose up -d --build
    ```

¡Listo! El servicio ahora está corriendo y es accesible en `http://localhost:8008`.

## 📖 Uso de la API

La API cuenta con documentación interactiva autogenerada, ideal para explorar y probar los endpoints.

- **Swagger UI**: [http://localhost:8008/docs](http://localhost:8008/docs)
- **Redoc**: [http://localhost:8008/redoc](http://localhost:8008/redoc)

### Endpoints Principales

- `GET /`: Endpoint de bienvenida para verificar que el servicio está activo.
- `POST /api/v1/scrape`: Dispara el proceso de scraping para los sitios configurados.

#### Ejemplo de Petición para `/api/v1/scrape`

Puedes usar `curl` o la interfaz de Swagger para enviar una petición.

**Cuerpo de la Petición (JSON):**

```json
{
  "sites": ["banco_ecofuturo", "banco_sol"]
}
```

**Ejemplo con `curl`:**

```sh
curl -X 'POST' \
  'http://localhost:8008/api/v1/scrape' \
  -H 'Content-Type: application/json' \
  -d '{
    "sites": ["banco_ecofuturo", "banco_sol"]
  }'
```

## 🧩 Cómo Añadir un Nuevo Scraper

La arquitectura está diseñada para que añadir un nuevo sitio sea un proceso sencillo y aislado.

1.  **Actualizar la Configuración**: Añade una nueva entrada en `config/sites.json` con la `key`, `url`, `base_url` y los selectores CSS para el nuevo sitio.
2.  **Crear la Clase del Scraper**: Crea un nuevo archivo en `app/services/scrapers/`, por ejemplo `nuevositio_scraper.py`. Dentro, crea una clase que herede de `BaseScraper` e implemente el método `scrape()`.
3.  **Registrar en la Fábrica**: Abre `app/services/factory.py`, importa tu nueva clase y añádela al diccionario `SCRAPER_REGISTRY`.

¡Eso es todo! No necesitas modificar la lógica de la API. Reinicia el contenedor con `docker-compose up -d --build` y ya podrás usar la nueva clave en tus peticiones.

## 🐳 Comandos Útiles de Docker

- **Ver logs en tiempo real**:

  ```sh
  docker-compose logs -f
  ```

- **Detener y eliminar el contenedor**:

  ```sh
  docker-compose down
  ```

- **Acceder a una terminal dentro del contenedor**:
  ```sh
  docker-compose exec scraper_service bash
  ```

## 📝 Configuración

- **Variables de Entorno (`.env`)**: Controla la configuración del servidor (puerto, host).
- **Lista de Sitios (`config/sites.json`)**: Define los sitios web objetivo, sus URLs y los selectores CSS. Permite modificar los scrapers sin tocar el código Python.

  **Ejemplo de Estructura:**

  ```json
  {
    "key_del_sitio": {
      "display_name": "Nombre Legible",
      "url": "URL de la página de licitaciones",
      "base_url": "URL base para enlaces relativos",
      "item_selector": "Selector CSS para el contenedor de una licitación",
      "title_selector": "Selector CSS para el título",
      "link_selector": "Selector CSS para el enlace"
    }
  }
  ```

---

_Este README se actualizará conforme el proyecto evolucione._
