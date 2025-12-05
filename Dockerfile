# Dockerfile

# Etapa 1: Imagen base oficial de Python
# Usamos la versión 'slim' para reducir el tamaño final de la imagen.
FROM python:3.11-slim as base

# Actualiza el gestor de paquetes e instala los certificados raíz.
# Esto es crucial para que 'requests' pueda verificar conexiones HTTPS.
RUN apt-get update && apt-get install -y ca-certificates && rm -rf /var/lib/apt/lists/*

# Evita que Python escriba archivos .pyc en el disco
ENV PYTHONDONTWRITEBYTECODE 1
# Asegura que la salida de Python se muestre inmediatamente en los logs del contenedor
ENV PYTHONUNBUFFERED 1

# Instala dependencias del sistema si fueran necesarias en el futuro
# Por ejemplo: RUN apt-get update && apt-get install -y gcc

# Etapa 2: Builder - Instalación de dependencias
FROM base as builder

# Establece el directorio de trabajo
WORKDIR /app

# Instala las dependencias de Python
# Copiamos solo requirements.txt primero para aprovechar el cache de Docker.
# Esta capa solo se reconstruirá si el archivo requirements.txt cambia.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Etapa 3: Final - Imagen de producción
FROM base as final

# Establece el directorio de trabajo
WORKDIR /app

# Copia las dependencias instaladas desde la etapa 'builder'
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copia el código fuente de la aplicación y los archivos de configuración
COPY ./app ./app
COPY ./config ./config

# Expone el puerto 80 dentro del contenedor. El mapeo al puerto del host (8008)
# se hará en docker-compose.yml.
EXPOSE 80

# Comando para ejecutar la aplicación cuando el contenedor se inicie.
# Uvicorn correrá en el puerto 80 dentro del contenedor.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "80"]