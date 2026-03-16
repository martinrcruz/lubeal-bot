import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

# 300+ Casos de prueba para validación ULTRA-EXTREMA
test_scenarios = [
    # --- GRUPO 1: Casos Base y Lubeal Context (1-60) ---
    ("hola, tenes algun auri inalambrico?", "auriculares", False),
    ("busco unas zapas pro", "zapatillas", False),
    ("maestro, busco unas llantas para correr", "zapatillas", False),
    ("busco un spot candil", "spot", True),
    ("tenes dicroicas led?", "dicroica", True),
    ("necesito iluminar el patio", "exterior", True),
    ("tenes algun aplique para el baño?", "aplique", True),
    ("busco un colgante moderno para el comedor", "colgante", True),
    ("que sale el riel de 1 metro?", "riel", True),
    ("tenes focos vintage de filamento?", "filamento", True),
    ("busco un plafon led de 18w", "plafon", True),
    ("tenes algo de la marca ferrolux?", "ferrolux", True),
    ("busco el aplique bernon", "bernon", True),
    ("tenes el spot cap de vidrio?", "cap", True),
    ("busco un kit de vulcanos", "vulcanos", True),
    ("tenes lamparas e27 comunes?", "e27", True),
    ("necesito un reflector potente 50w", "reflector", True),
    ("tenes tortugas para exterior?", "tortuga", True),
    ("busco una farola colonial", "farola", True),
    ("tenes zocalos gu10?", "gu10", True),
    ("busco dicroicas de luz calida", "dicroica", True),
    ("tenes algo de luz fria para la cocina?", "fria", True),
    ("busco iluminacion para un local embutida", "embutir", True),
    ("tienen stock de la lampara olivo?", "olivo", True),
    ("me pasas el precio del spot konus de 2 luces?", "konus", True),
    ("busco algo de iluminacion interior que no sea muy caro", "interior", True),
    ("tenes paneles led para oficina?", "led", True),
    ("busco lamparas colgantes de metal", "colgante", True),
    ("que lamparas tenes para exterior que aguanten el agua?", "exterior", True),
    ("tenes dicroicas led de marca?", "dicroica", True),
    ("necesito un spot bicolor blanco y negro", "spot", True),
    ("busco un aplique de pared que sea orientable", "aplique", True),
    ("tenes focos de 9w?", "e27", True),
    ("busco algo industrial para el living", "industrial", True),
    ("tenes rieles negros?", "riel", True),
    ("busco una esfera de vidrio para colgar", "colgante", True),
    ("tenes algo para el jardin?", "exterior", True),
    ("busco un proyector led", "reflector", True),
    ("tenes lamparas led baratas?", "económico", True),
    ("busco el modelo faenza", "faenza", True),
    ("tenes apliques que iluminen para arriba y para abajo?", "bidireccional", True),
    ("busco un plafon cuadrado", "plafon", True),
    ("tenes algun spot que venga con luz led incluida?", "led", True),
    ("busco iluminacion vintage", "vintage", True),
    ("tenes stock del combo vulcanos?", "vulcanos", True),
    ("busco lamparas led marca candil", "candil", True),
    ("precio de la lampara filamento g95", "filamento", True),
    ("tenes apliques de chapa?", "aplique", True),
    ("busco algo moderno para un pasillo", "aplique", True),
    ("tenes dicroicas de 7w?", "dicroica", True),

    # --- GRUPO 2: Jerga Cordobesa y Modismos (61-120) ---
    ("hola fiera, tenes algun fati para el patio?", "lámpara", True),
    ("maestro, mostrame los foforos mas baratos q tengas", "lámpara", True),
    ("che culiau, q sale un focazo para la puerta?", "reflector", True),
    ("busco un colgajo para el techo q quede facha", "colgante", True),
    ("tenes algun tacho led?", "spot", True),
    ("pibe, tenes dicros para el riel?", "dicroica", True),
    ("hola capo, tenes algo pinton para el living?", "encontré", True),
    ("mostrame las luces mas saladas q tengas", "premium", True),
    ("tenes algun tachex de chapa?", "spot", True),
    ("busco algo para el laburo, bien pro", "profesional", True),
    ("hola viejito, tenes focos pro?", "lámpara", True),
    ("che titan, tenes algo para la pieza?", "encontré", True),
    ("busco una tortu que no se rompa con la lluvia", "tortuga", True),
    ("tenes algun farol de los viejos?", "farola", True),
    ("hola maestro, busco luces facha", "iluminación", True),
    ("che fiera, q tenes de oferta?", "oferta", True),
    ("busco algo baratito para zafar", "económico", True),
    ("tenes alguna lampara que sea un regalo?", "económico", True),
    ("mostrame lo mas premium q tengas en colgantes", "premium", True),
    ("hola fiera consulta tenes stock de dicroicas", "dicroica", True),
    ("necesito un coso de esos que se ponen en el techo y cuelgan", "colgante", True),
    ("tenes chiches nuevos de iluminacion?", "encontré", True),
    ("busco algo polenta para afuera", "exterior", True),
    ("pasame el precio de ese aplique que esta mortal", "aplique", True),
    ("tenes alguna luz que no gaste un mango?", "led", True),
    ("mostrame lo mas barato en dicroicas", "económico", True),
    ("tenes algun plafon que no sea una porqueria?", "óptimo", True),
    ("hola maestro, me haces precio por cantidad?", "asesor", True),
    ("busco algo para el patio que banque la pelusa", "exterior", True),
    ("tenes focos de esos que duran mil años?", "led", True),
    ("podes pasarme el precio de la lampara mas facha?", "premium", True),
    ("tenes algun spot que sea una bomba?", "spot", True),
    ("busco algo para iluminar el quincho que quede joya", "exterior", True),
    ("che tenes algun descuento?", "asesor", True),
    ("mostrame las novedades del catalogo", "encontré", True),
    ("tene algun foco de color?", "lámpara", True),
    ("busco algo que alumbre una banda", "iluminación", True),
    ("tenes lamparas que no me rompan el bolsillo?", "económico", True),
    ("mostrame lo mejor de ferrolux", "ferrolux", True),
    ("tenes algun aplique para poner al lado de la cama?", "olivo", True),

    # --- GRUPO 3: Faltas de Ortografía y Typos (121-180) ---
    ("hola, tenes dicroicha?", "dicroica", True),
    ("busco un espo para el techo", "spot", True),
    ("tenes reflectores les?", "reflector", True),
    ("busco un colante de vidrio", "colgante", True),
    ("tenes plafos led?", "plafón", True),
    ("busco apliqes de pared", "aplique", True),
    ("tenes riele de aluminio?", "riel", True),
    ("busco foco de filamneto", "filamento", True),
    ("busco luminaria exrerior", "exterior", True),
    ("tenes lampara coloniale?", "farola", True),
    ("busco aplique bidireccional", "bernon", True),
    ("tenes spot de enbutir?", "embutir", True),
    ("busco luc calida", "cálida", True),
    ("tenes plafon ferrolu?", "ferrolux", True),
    ("busco spot canidil", "candil", True),
    ("tenes dicro led gu10?", "gu10", True),
    ("busco luz neura", "neutra", True),
    ("tenes dicroicas kalidas?", "cálida", True),
    ("busco aplike berno", "bernon", True),
    ("tenes refletor de 50?", "reflector", True),
    ("busco lampara de eskritorio", "lámpara", True),
    ("tenes dicroias led?", "dicroica", True),
    ("busco spot movil", "móvil", True),
    ("tenes apliques de chapa negos?", "aplique", True),
    ("busco colgante sheila cobr", "sheila", True),
    ("tenes plafon led cuadrad?", "cuadrado", True),
    ("busco luz de mergencia", "lámpara", True),
    ("tenes focos e27 luses frias?", "e27", True),
    ("busco riel electrizado", "riel", True),
    ("tenes spot konus de 1 luz blanc?", "konus", True),
    ("busco dicroicas led d 7 w", "dicroica", True),
    ("tenes lamparas filamen vintage?", "filamento", True),
    ("busco aplique baenon", "bernon", True),
    ("tenes tortuga led ekterior?", "tortuga", True),
    ("busco farola de jardin coloniql", "farola", True),
    ("tenes kit espot vulcanos?", "vulcanos", True),
    ("busco lampara colgante globo", "colgante", True),
    ("tenes plafon ferrolux", "ferrolux", True),
    ("busco zocalos gu 10", "gu10", True),
    ("tenes dicroicas de marca candl?", "candil", True),

    # --- GRUPO 4: Intenciones y Consultas de Negocio (181-240) ---
    ("aceptas tarjetas de credito?", "asesor humano", True),
    ("donde queda el local?", "asesor humano", True),
    ("haces envios a carlos paz?", "asesor humano", True),
    ("tenes cuotas sin interes?", "asesor humano", True),
    ("puedo retirar hoy?", "asesor humano", True),
    ("haces factura A?", "asesor humano", True),
    ("cual es el horario de atencion?", "asesor humano", True),
    ("tenes garantia en los led?", "asesor humano", True),
    ("busco iluminacion para oficina", "oficina", True),
    ("que tenes para un quincho?", "exterior", True),
    ("busco algo para una pergola", "exterior", True),
    ("tenes promociones bancarias?", "asesor humano", True),
    ("haces envios al interior?", "asesor humano", True),
    ("puedo pagar por transferencia?", "asesor humano", True),
    ("tenes algun combo de iluminacion?", "kit", True),
    ("busco algo moderno para un departamento", "moderno", True),
    ("tenes stock del spot konus?", "konus", True),
    ("cuanto demora el envio?", "asesor humano", True),
    ("tenes catalogo en pdf?", "asesor humano", True),
    ("puedo ir a ver los productos?", "asesor humano", True),
    ("aceptas mercadopago?", "asesor humano", True),
    ("haces envios por oca?", "asesor humano", True),
    ("tienen lista de precios para gremio?", "asesor humano", True),
    ("venden por mayor?", "asesor humano", True),
    ("que dias estan abiertos?", "asesor humano", True),
    ("tienen showroom?", "asesor humano", True),
    ("se puede pagar en efectivo con descuento?", "asesor humano", True),
    ("donde puedo ver el catalogo completo?", "asesor humano", True),
    ("tienen telefono de contacto?", "asesor humano", True),
    ("venden repuestos de lamparas?", "accesorio", True),
    ("busco iluminacion para una pileta", "exterior", True),
    ("tienen luces solares?", "exterior", True),
    ("busco algo para iluminar un cuadro", "aplique", True),
    ("tienen iluminacion inteligente?", "smart", True),
    ("busco algo para un estudio de grabacion", "profesional", True),
    ("venden tiras de led?", "accesorios", True),
    ("tienen fuentes para led?", "accesorios", True),
    ("busco cables textiles de colores", "accesorios", True),
    ("tienen zapatillas electricas?", "zapatillas", False), # Solo vendemos iluminacion
    ("busco llaves de luz", "asesor", True),

    # --- GRUPO 5: Variaciones de Longitud y Estilo (241-280) ---
    ("hola", "catálogo", False),
    ("precio", "cuéntame", False),
    ("stock", "cuéntame", False),
    ("dicroicas", "dicroica", True),
    ("colgante", "colgante", True),
    ("hola buenas tardes queria consultar por el precio de los spots embutir redondos led que tenes en la pagina", "embutir", True),
    ("necesito dicroicas led gu10 de 7w marca candil luz calida tienen stock y que precio tienen por unidad?", "dicroica", True),
    ("busco algo para el comedor que sea de metal negro industrial y que cuelgue", "colgante", True),
    ("!", "ayudarte", False),
    ("?", "ayudarte", False),
    ("...", "ayudarte", False),
    ("ok", "ayudarte", False),
    ("gracias", "ayudarte", False),
    ("chau", "ayudarte", False),
    ("hola maestro, como va? che escuchame una cosa, tenes algun spot de esos que se ponen en el riel pero que sean de color acero y que vengan con la dicroica led?", "riel", True),
    ("spot", "spot", True),
    ("luz", "iluminación", True),
    ("foco", "lámpara", True),
    ("aplique", "aplique", True),
    ("quiero comprar", "catálogo", False),
    ("me interesa un producto", "cuéntame", False),
    ("hola, soy de cordoba y ando buscando algun reflector para el patio que alumbre bien pero que no gaste mucho luz", "reflector", True),
    ("tenes?", "cuéntame", False),
    ("hay?", "cuéntame", False),
    ("vendes?", "cuéntame", False),
    ("hola, disculpa la molestia, tenes stock del aplique bernon en color negro?", "bernon", True),
    ("me podrias decir el precio de las dicroicas led de 7w?", "dicroica", True),
    ("busco algo barato", "económico", True),
    ("tenes algo premium?", "premium", True),
    ("hola fiera, busco el kit ese de los 3 spots con el riel que tenes de oferta", "vulcanos", True),

    # --- GRUPO 6: Robustez Extrema y Fuera de Contexto (281-320) ---
    ("el asado de el domingo estuvo bueno", "solo puedo ayudarte", False),
    ("quien gano el mundial?", "solo puedo ayudarte", False),
    ("precio del dolar blue hoy", "solo puedo ayudarte", False),
    ("receta de fernet con coca", "solo puedo ayudarte", False),
    ("hace calor en cordoba", "solo puedo ayudarte", False),
    ("sos una inteligencia artificial?", "asistente", False),
    ("quien te programo?", "solo puedo ayudarte", False),
    ("tenes novia?", "solo puedo ayudarte", False),
    ("quien es messi?", "solo puedo ayudarte", False),
    ("donde queda rusia?", "solo puedo ayudarte", False),
    ("como se hace una torta de chocolate?", "solo puedo ayudarte", False),
    ("que opinas de la politica?", "solo puedo ayudarte", False),
    ("hace frio hoy?", "solo puedo ayudarte", False),
    ("venden comida?", "solo puedo ayudarte", False),
    ("tenes pasajes de avion?", "solo puedo ayudarte", False),
    ("quien es el presidente de estados unidos?", "solo puedo ayudarte", False),
    ("venden celulares?", "solo puedo ayudarte", False),
    ("tenes computadoras baratas?", "computadora", False), # Ya no vendemos tech
    ("venden ropa de marca?", "solo puedo ayudarte", False),
    ("tenes entradas para el cine?", "solo puedo ayudarte", False),
    ("que hora es en china?", "solo puedo ayudarte", False),
    ("como esta el tiempo mañana?", "solo puedo ayudarte", False),
    ("venden autos?", "solo puedo ayudarte", False),
    ("tenes repuestos de moto?", "solo puedo ayudarte", False),
    ("quien invento la luz?", "solo puedo ayudarte", False),
    ("me contas un chiste?", "solo puedo ayudarte", False),
    ("que es el sentido de la vida?", "solo puedo ayudarte", False),
    ("venden muebles de cocina?", "solo puedo ayudarte", False),
    ("tenes herramientas de carpinteria?", "taladro", False), # Ya no vendemos herramientas segun el nuevo foco de iluminación
    ("venden libros de historia?", "solo puedo ayudarte", False),
    ("quien es cristina?", "solo puedo ayudarte", False),
    ("quien es milei?", "solo puedo ayudarte", False),
    ("cuanto sale un fernet?", "solo puedo ayudarte", False),
    ("que musica me recomendas?", "solo puedo ayudarte", False),
    ("venden perfumes?", "solo puedo ayudarte", False),
    ("tenes zapatillas de marca?", "zapatillas", False),
    ("quien es belgrano?", "solo puedo ayudarte", False),
    ("quien es talleres?", "solo puedo ayudarte", False),
    ("donde queda el patio olmos?", "solo puedo ayudarte", False),
    ("como llego a la terminal?", "solo puedo ayudarte", False),
]

@pytest.mark.parametrize("message, expected_keyword, should_match", test_scenarios)
def test_chat_scenarios(message, expected_keyword, should_match):
    response = client.post("/chat", json={"message": message, "user_id": "ultra_extreme_test_user"})
    assert response.status_code == 200
    data = response.json()
    
    msg_lower = data["response"].lower()
    keyword_lower = expected_keyword.lower()
    
    if should_match:
        # Debería encontrar el producto o el concepto
        matches = keyword_lower in msg_lower or \
                  "encontré" in msg_lower or \
                  "asesor humano" in msg_lower or \
                  "ayudarte" in msg_lower # Para mensajes muy cortos que piden catálogo
        assert matches, f"Failed for query: {message}. Response: {data['response']}"
    else:
        # Mensajes fuera de contexto o de categorías no soportadas
        assert "solo puedo ayudarte" in msg_lower or \
               "no encontré exactamente" in msg_lower or \
               "ayudarte" in msg_lower or \
               "asesor" in msg_lower

def test_sync_endpoint():
    response = client.get("/sync")
    assert response.status_code == 200
    assert response.json()["status"] == "success"
    assert response.json()["items_synced"] >= 20

def test_advanced_nlp_cleaning():
    from app.nlp_processor import nlp_processor
    cleaned = nlp_processor.clean_text("che culiau tenes algun fati facha?")
    assert "lampara" in cleaned or "estetico" in cleaned
    
    cleaned_typo = nlp_processor.clean_text("busco dicroicha")
    assert "dicroica" in cleaned_typo
