import re
from rapidfuzz import process, fuzz

# Diccionario de jerga cordobesa y sinónimos locales
COrdoba_SYNONYMS = {
    "llantas": "zapatillas",
    "zapas": "zapatillas",
    "lompa": "pantalon",
    "remera": "remera",
    "chomba": "remera",
    "auri": "auriculares",
    "auris": "auriculares",
    "celu": "celular",
    "compu": "computadora",
    "notebook": "computadora",
    "barat": "economico",
    "barato": "economico",
    "oferta": "economico",
    "regalo": "economico",
    "caro": "premium",
    "salado": "premium",
    "facha": "estetico",
    "pinton": "estetico",
    "laburo": "profesional",
    "chamba": "profesional",
    # Electricidad/Iluminación
    "fati": "lampara",
    "foco": "lampara",
    "foforo": "lampara",
    "luces": "iluminacion",
    "luz": "iluminacion",
    "focazo": "reflector",
    "dicro": "dicroica",
    "dicros": "dicroica",
    "tacho": "spot",
    "tachex": "spot",
    "colgajo": "colgante",
    "tortu": "tortuga",
    "farol": "farola",
}

# Modismos a ignorar
MODISMOS_A_IGNORAR = [
    "culiau", "che", "hola", "maestro", "capo", "fiera", "titán", "viejito",
    "boludo", "q", "que", "hace", "podes", "tenes", "busco", "necesito",
    "quería", "consultar", "gracias", "chau", "nos", "vemos"
]

class NLPProcessor:
    def __init__(self):
        self.synonyms = COrdoba_SYNONYMS
        self.blacklist = MODISMOS_A_IGNORAR

    def clean_text(self, text: str) -> str:
        """
        Limpia el texto del usuario, eliminando modismos y corrigiendo jerga.
        """
        # Convertir a minúsculas y quitar caracteres especiales
        text = text.lower()
        text = re.sub(r'[^\w\s]', '', text)
        
        # Tokenizar
        tokens = text.split()
        
        # Filtrar modismos y palabras vacías
        filtered_tokens = [t for t in tokens if t not in self.blacklist]
        
        # Traducir jerga
        processed_tokens = []
        for token in filtered_tokens:
            if token in self.synonyms:
                processed_tokens.append(self.synonyms[token])
            else:
                # Intento de corrección ortográfica ligera con RapidFuzz si la palabra es larga
                if len(token) > 4:
                    match = process.extractOne(token, list(self.synonyms.keys()), scorer=fuzz.WRatio)
                    if match and match[1] > 85:  # Score de similitud
                        processed_tokens.append(self.synonyms[match[0]])
                        continue
                processed_tokens.append(token)
                
        return " ".join(processed_tokens)

    def is_out_of_context(self, text: str) -> bool:
        """
        Determina si el mensaje está totalmente fuera del contexto de ventas de Lubeal.
        """
        # Palabras clave que indican una intención de compra o consulta de catálogo
        context_keywords = ["precio", "cuanto", "sale", "tenes", "hay", "stock", "donde", "comprar", "vendes", "busco", "necesito", "quería"]
        
        # Palabras prohibidas que indican fuera de contexto (política, deportes, etc)
        out_of_context_list = ["presidente", "futbol", "clima", "tiempo", "messi", "politica", "dolar", "asado", "partido", "mundial", "chiste", "novia", "moto", "auto", "comida"]
        
        text_lower = text.lower()
        
        # Si contiene palabras explícitamente fuera de contexto
        if any(word in text_lower for word in out_of_context_list):
            return True
            
        # Si es una pregunta o afirmación que no tiene nada que ver con productos de Lubeal
        cleaned = self.clean_text(text)
        # Lista de categorías de productos válidas (ampliada)
        valid_products = ["zapatillas", "pantalon", "auriculares", "herramienta", "remera", "computadora", "reloj", 
                          "lampara", "iluminacion", "reflector", "dicroica", "spot", "colgante", "tortuga", "farola",
                          "riel", "plafon", "aplique", "foco", "gu10", "e27", "led", "ferrolux", "candil", "vulcanos",
                          "regulacion", "seguridad", "normativa", "compatibilidad", "zocalo", "instalacion"]
        
        # Si no tiene palabras clave de contexto NI productos válidos
        has_context = any(word in text_lower for word in context_keywords)
        
        # Filtrar zapatillas/ropa si no están en el catálogo (fuera de contexto actual de iluminación)
        out_of_focus_products = ["zapatillas", "pantalon", "remera", "computadora", "reloj", "celular"]
        if any(word in cleaned for word in out_of_focus_products):
            return True

        has_product = any(word in cleaned for word in valid_products)
        
        # Preguntas generales sin intención de compra
        is_general_question = any(word in text_lower for word in ["quien", "como", "cuando", "porque"])
        if is_general_question and not has_context:
            return True

        if not has_context and not has_product:
            # Si el mensaje es lo suficientemente largo como para no ser un saludo simple
            if len(cleaned.split()) > 1:
                return True
                
        # Casos específicos de "donde" que no son sobre el local
        if "donde" in text_lower and not any(word in text_lower for word in ["local", "tienda", "sucursal", "comprar"]):
            # Si menciona algo muy específico que no es el local (ej: patio olmos)
            if any(word in text_lower for word in ["patio olmos", "terminal", "rusia", "china"]):
                return True

        return False

nlp_processor = NLPProcessor()
