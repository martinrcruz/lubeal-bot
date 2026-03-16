# Usar una imagen base ligera de Python
FROM python:3.11-slim

# Evitar que Python genere archivos .pyc y use buffer de salida
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Establecer directorio de trabajo
WORKDIR /app

# Instalar dependencias del sistema necesarias para construir algunas librerías
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements e instalar
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Descargar el modelo de fastembed durante la construcción de la imagen
# para que esté disponible offline y el arranque sea más rápido
RUN python -c "from fastembed import TextEmbedding; TextEmbedding(model_name='BAAI/bge-small-en-v1.5')"

# Copiar el código de la aplicación
COPY ./app ./app

# Exponer el puerto de FastAPI
EXPOSE 8080

# Comando para ejecutar la aplicación (DigitalOcean usa PORT env var si se define)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
