import os
from typing import List, Tuple
from fastembed import TextEmbedding
import chromadb
from chromadb.config import Settings
from .database import SessionLocal, Product

# Configuración de ChromaDB
CHROMA_DATA_PATH = "./chroma_db"
COLLECTION_NAME = "lubeal_products"

class VectorStore:
    def __init__(self):
        # Modelo ultra-ligero para correr sin Torch (CPU)
        self.model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")
        self.client = chromadb.PersistentClient(path=CHROMA_DATA_PATH)
        self.collection = self.client.get_or_create_collection(name=COLLECTION_NAME)

    def sync_from_db(self):
        """
        Lee los productos de SQLite y los vectoriza en ChromaDB.
        """
        db = SessionLocal()
        products = db.query(Product).all()
        
        ids = []
        documents = []
        metadatas = []
        
        for p in products:
            # Combinar nombre y descripción para mejor semántica
            content = f"{p.name}: {p.description} ({p.category})"
            ids.append(str(p.id))
            documents.append(content)
            metadatas.append({
                "name": p.name,
                "slug": p.slug,
                "sku": p.sku,
                "price": p.price,
                "stock": p.stock,
                "category": p.category
            })
        
        if ids:
            # fastembed.embed retorna un generador, lo convertimos a lista
            embeddings = list(self.model.embed(documents))
            # Convertir de numpy array a lista para ChromaDB
            embeddings_list = [e.tolist() for e in embeddings]
            
            self.collection.upsert(
                ids=ids,
                embeddings=embeddings_list,
                metadatas=metadatas,
                documents=documents
            )
        
        db.close()
        return len(ids)

    def search(self, query: str, top_k: int = 3) -> List[dict]:
        """
        Busca productos relevantes usando similitud semántica.
        """
        # fastembed.embed retorna un generador
        query_embedding = list(self.model.embed([query]))[0].tolist()
        
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )
        
        # Formatear resultados
        hits = []
        if results['ids'] and results['ids'][0]:
            for i in range(len(results['ids'][0])):
                hits.append({
                    "id": results['ids'][0][i],
                    "name": results['metadatas'][0][i]['name'],
                    "slug": results['metadatas'][0][i]['slug'],
                    "sku": results['metadatas'][0][i]['sku'],
                    "price": results['metadatas'][0][i]['price'],
                    "stock": results['metadatas'][0][i]['stock'],
                    "distance": results['distances'][0][i]
                })
        
        return hits

vector_store = VectorStore()
