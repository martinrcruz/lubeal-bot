from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from .models import ChatRequest, ChatResponse, SyncResponse
from .database import init_db
from .nlp_processor import nlp_processor
from .vector_store import vector_store
import uvicorn

# Almacén de contexto en memoria para coherencia multi-turno
user_context = {}

app = FastAPI(
    title="Lubeal AI Assistant",
    description="Asistente de ventas ultra-liviano para Lubeal - Córdoba, Argentina",
    version="1.0.0"
)

# Configuración de CORS para producción
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # En producción se debe restringir a https://lubeal.com.ar
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    # Inicializar DB y Vector Store
    init_db()
    vector_store.sync_from_db()

@app.get("/")
async def root():
    return {"message": "Lubeal AI Assistant API is running"}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    raw_message = request.message
    user_id = request.user_id
    
    # 1. Recuperar contexto anterior si existe
    context = user_context.get(user_id, "")
    
    # Si la consulta actual es ambigua o corta (ej: "y el precio?"), 
    # intentar combinarla con el contexto anterior
    if any(word in raw_message.lower() for word in ["precio", "cuanto", "sale", "stock", "tenes", "hay"]) and \
       len(raw_message.split()) < 4 and context:
        raw_message = f"{context} {raw_message}"
    
    # 2. Filtro de fuera de contexto
    if nlp_processor.is_out_of_context(raw_message):
        return ChatResponse(
            response="¡Hola! Por el momento solo puedo ayudarte con consultas sobre nuestros productos de iluminación (spots, apliques, colgantes, rieles, lámparas LED). ¿Te interesa saber sobre algo de nuestro catálogo?"
        )
    
    # 3. Pre-procesamiento Cordobés
    cleaned_message = nlp_processor.clean_text(raw_message)
    
    # 4. Búsqueda Semántica
    results = vector_store.search(cleaned_message, top_k=2)
    
    # 5. Detectar intención de "Agregar al Carrito"
    is_cart_intent = any(word in cleaned_message.lower() for word in ["agrega", "comprar", "quiero", "carrito", "añadir"]) and \
                    not any(word in cleaned_message.lower() for word in ["precio", "stock", "tenes", "donde"])
    
    # Guardar contexto (producto encontrado para el siguiente turno o para agregar al carrito)
    if results:
        user_context[user_id] = results[0] # Guardamos el objeto completo del producto más relevante
    
    # Si es intención de carrito y tenemos un producto en contexto
    if is_cart_intent and user_id in user_context:
        product = user_context[user_id]
        return ChatResponse(
            response=f"¡Excelente elección! He añadido **{product['name']}** a tu carrito de compras. ¿Te gustaría ver algo más o preferís finalizar tu pedido?",
            action={"type": "ADD_TO_CART", "product": product}
        )
    
    # 3.1. Validar si es una consulta técnica, de seguridad o compatibilidad
    is_tech = any(word in cleaned_message for word in ["seguridad", "instalacion", "normativa", "regulacion", "compatibilidad", "zocalo"])
    
    # 4. Generación de Respuesta por Plantilla
    if not results or (results[0]['distance'] > 0.75): # Umbral de similitud optimizado para fastembed (BGE)
        return ChatResponse(
            response="¡Hola! Por el momento no encontré exactamente eso en nuestro catálogo, pero podés contactar a un asesor humano para una búsqueda personalizada. ¿Buscabas algo más?"
        )
    
    # Armar respuesta basada en resultados
    res_text = "¡Hola! Encontré esto que te puede servir:\n"
    for r in results:
        status = "en stock" if r['stock'] > 0 else "sin stock por el momento"
        res_text += f"- {r['name']} a ${r['price']:,} ({status}).\n"
    
    if is_tech:
        res_text += "\n⚠️ **Nota Técnica:** Recordá siempre realizar las instalaciones eléctricas con personal matriculado y seguir las normativas de seguridad AEA. Verificá que el zócalo de la lámpara coincida con el artefacto.\n"

    res_text += "¿Te interesa ver más detalles o comprar alguno?"
    
    return ChatResponse(response=res_text)

@app.get("/sync", response_model=SyncResponse)
async def sync_catalog():
    try:
        count = vector_store.sync_from_db()
        return SyncResponse(status="success", items_synced=count)
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
