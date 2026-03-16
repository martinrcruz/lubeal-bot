import json
import random

# Categorías y plantillas para generar 2500 casos de prueba
PRODUCT_KEYWORDS = ["dicroica", "spot", "aplique", "riel", "plafon", "colgante", "tortuga", "farola", "foco", "lampara"]
RELATED_CATEGORIES = ["iluminacion interior", "iluminacion exterior", "accesorios", "lamparas colgantes"]
UNRELATED_TOPICS = ["futbol", "clima", "politica", "recetas", "asado", "autos", "motos", "ropa", "libros", "viajes"]
CORDOBES_MODISMS = ["culiau", "fiera", "maestro", "capo", "viejito", "titán", "viste", "che"]
TYPOS = {"dicroica": "dicroicha", "spot": "espo", "riel": "riele", "plafon": "plafos", "colgante": "colante"}
LANGUAGES = ["en", "pt", "es"]

def generate_test_cases():
    test_cases = []
    
    # 1. Consultas de Productos (Relacionados) - ~500 casos
    for i in range(500):
        kw = random.choice(PRODUCT_KEYWORDS)
        modism = random.choice(CORDOBES_MODISMS) if random.random() > 0.5 else ""
        query = f"{modism} tenes {kw}?".strip()
        test_cases.append({"message": query, "expected": kw, "match": True, "category": "product_related"})

    # 2. Consultas de Productos (No Relacionados / Fuera de contexto) - ~300 casos
    for i in range(300):
        topic = random.choice(UNRELATED_TOPICS)
        query = f"que opinas de {topic}?"
        test_cases.append({"message": query, "expected": "solo puedo ayudarte", "match": False, "category": "out_of_context"})

    # 3. Procesos de Cotización y Precios - ~300 casos
    price_queries = ["cuanto sale", "precio de", "pasame el presupuesto de", "cotizacion para"]
    for i in range(300):
        kw = random.choice(PRODUCT_KEYWORDS)
        query = f"{random.choice(price_queries)} {kw}"
        test_cases.append({"message": query, "expected": kw, "match": True, "category": "pricing"})

    # 4. Soporte Post-Venta, Garantías y Devoluciones - ~200 casos
    support_queries = ["garantia", "devolucion", "fallo el producto", "no anda", "cambio"]
    for i in range(200):
        query = random.choice(support_queries)
        test_cases.append({"message": query, "expected": "asesor humano", "match": True, "category": "support"})

    # 5. FAQ Técnica y Compatibilidad - ~200 casos
    tech_queries = ["como se instala", "es compatible con", "que zocalo usa", "funciona con led"]
    for i in range(200):
        kw = random.choice(PRODUCT_KEYWORDS)
        query = f"{random.choice(tech_queries)} {kw}"
        test_cases.append({"message": query, "expected": "encontré", "match": True, "category": "technical"})

    # 6. Stock y Disponibilidad - ~200 casos
    stock_queries = ["hay stock", "tenes disponible", "cuantos te quedan"]
    for i in range(200):
        kw = random.choice(PRODUCT_KEYWORDS)
        query = f"{random.choice(stock_queries)} {kw}"
        test_cases.append({"message": query, "expected": kw, "match": True, "category": "stock"})

    # 7. Métodos de Pago y Envío - ~200 casos
    payment_queries = ["tarjeta", "cuotas", "mercadopago", "envio", "donde estan"]
    for i in range(200):
        query = random.choice(payment_queries)
        test_cases.append({"message": query, "expected": "asesor humano", "match": True, "category": "payment_shipping"})

    # 8. Clientes Corporativos vs Particulares - ~100 casos
    corp_queries = ["factura A", "venta mayorista", "presupuesto para obra", "gremio"]
    for i in range(100):
        query = random.choice(corp_queries)
        test_cases.append({"message": query, "expected": "asesor humano", "match": True, "category": "corporate"})

    # 9. Escenarios de Borde: Typos y Coloquial - ~200 casos
    for i in range(200):
        kw_real = random.choice(list(TYPOS.keys()))
        kw_typo = TYPOS[kw_real]
        query = f"tenes {kw_typo}?"
        test_cases.append({"message": query, "expected": kw_real, "match": True, "category": "edge_typos"})

    # 10. Multilingüe y Emergencias - ~100 casos
    emergency_queries = ["se rompio un caño", "fuego en el tablero", "emergencia electrica"]
    for i in range(50):
        query = random.choice(emergency_queries)
        test_cases.append({"message": query, "expected": "asesor", "match": True, "category": "emergency"})
    
    multilang = {"en": "Do you have lamps?", "pt": "Você tem lâmpadas?"}
    for i in range(50):
        lang = random.choice(list(multilang.keys()))
        test_cases.append({"message": multilang[lang], "expected": "encontré", "match": True, "category": "multilingual"})

    # 11. Productos Descontinuados / No encontrados - ~200 casos
    discontinued = ["zapatillas nike", "celular samsung", "taladro black decker"]
    for i in range(200):
        item = random.choice(discontinued)
        test_cases.append({"message": f"tenes {item}?", "expected": "no encontré", "match": False, "category": "discontinued"})

    # Ajustar para llegar a exactamente 2500 si es necesario (relleno)
    current_count = len(test_cases)
    if current_count < 2500:
        for i in range(2500 - current_count):
            kw = random.choice(PRODUCT_KEYWORDS)
            test_cases.append({"message": f"consulta {i}: {kw}", "expected": kw, "match": True, "category": "filler"})

    return test_cases

if __name__ == "__main__":
    data = generate_test_cases()
    with open("tests/test_data_2500.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Generados {len(data)} casos de prueba en tests/test_data_2500.json")
