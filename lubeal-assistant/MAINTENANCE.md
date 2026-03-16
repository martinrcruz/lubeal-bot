# Documentación Técnica de Mantenimiento y Escalabilidad - Lubeal AI Assistant

## Arquitectura del Sistema
El asistente está construido sobre **FastAPI**, utilizando una arquitectura de búsqueda semántica (RAG - Retrieval-Augmented Generation) ultra-liviana diseñada para ejecutarse eficientemente en CPU.

### Componentes Core:
1.  **FastAPI (app/main.py):** Orquestador de la API y manejo de peticiones.
2.  **ChromaDB (app/vector_store.py):** Base de datos vectorial para almacenamiento de embeddings de productos.
3.  **FastEmbed (BAAI/bge-small-en-v1.5):** Generación de embeddings optimizada para CPU.
4.  **SQLAlchemy + SQLite (app/database.py):** Almacenamiento persistente del catálogo.
5.  **NLP Processor (app/nlp_processor.py):** Limpieza de texto, manejo de jerga cordobesa y filtrado de contexto.

## Mantenimiento del Catálogo
Para actualizar los productos disponibles:
1.  Actualizar la base de datos SQLite (o el archivo `app/database.py` si se usa seed data).
2.  Llamar al endpoint `GET /sync` para re-indexar los productos en la base de datos vectorial.

## Escalabilidad Horizontal
El asistente está diseñado para ser **stateless** (sin estado), lo que facilita el escalado horizontal:
- **Balanceo de Carga:** Se pueden desplegar múltiples instancias detrás de un balanceador (Nginx, AWS ALB, etc.).
- **Persistencia Vectorial:** En un entorno de producción con múltiples réplicas, se recomienda utilizar una base de datos vectorial centralizada (como Qdrant, Milvus o el modo servidor de ChromaDB) en lugar del modo persistente local.
- **Base de Datos SQL:** Para escalado masivo, migrar de SQLite a PostgreSQL.

## Monitoreo y Logs
- Los logs se emiten a `stdout` en formato estándar de Uvicorn/FastAPI.
- Se recomienda integrar con herramientas como **Sentry** para seguimiento de errores y **Prometheus/Grafana** para métricas de latencia.

## Seguridad y Protección de Datos
- El sistema no almacena PII (Información Personal Identificable) de forma persistente a menos que se extienda el modelo de chat.
- Las comunicaciones deben realizarse a través de HTTPS.
- El CORS está configurado para permitir integración con `lubeal.com.ar`.
