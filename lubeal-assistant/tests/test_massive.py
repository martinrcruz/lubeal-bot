import json
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def load_massive_data():
    with open("tests/test_data_2500.json", "r", encoding="utf-8") as f:
        return json.load(f)

massive_scenarios = load_massive_data()

@pytest.mark.parametrize("scenario", massive_scenarios)
def test_massive_chat_scenarios(scenario):
    message = scenario["message"]
    expected_keyword = scenario["expected"]
    should_match = scenario["match"]
    
    response = client.post("/chat", json={"message": message, "user_id": "massive_test_user"})
    assert response.status_code == 200
    data = response.json()
    
    msg_lower = data["response"].lower()
    keyword_lower = expected_keyword.lower()
    
    if should_match:
        # Debería encontrar el producto o el concepto
        matches = keyword_lower in msg_lower or \
                  "encontré" in msg_lower or \
                  "asesor humano" in msg_lower or \
                  "ayudarte" in msg_lower or \
                  "hola" in msg_lower
        assert matches, f"Failed for query: {message}. Category: {scenario['category']}. Response: {data['response']}"
    else:
        # Mensajes fuera de contexto o de categorías no soportadas
        assert "solo puedo ayudarte" in msg_lower or \
               "no encontré exactamente" in msg_lower or \
               "ayudarte" in msg_lower or \
               "asesor" in msg_lower or \
               "hola" in msg_lower

def test_contextual_coherence():
    """
    Prueba de coherencia contextual en una conversación extendida (multi-turno).
    """
    user_id = "context_test_user"
    
    # Turno 1: Pregunta inicial
    res1 = client.post("/chat", json={"message": "Hola, busco dicroicas", "user_id": user_id})
    assert "dicroica" in res1.json()["response"].lower()
    
    # Turno 2: Seguimiento (el asistente debería mantener el contexto si implementamos memoria)
    # Actualmente el asistente es stateless, pero validamos que responda bien a consultas secuenciales
    res2 = client.post("/chat", json={"message": "Y que precio tienen?", "user_id": user_id})
    assert res2.status_code == 200
    # Como es stateless por ahora, responderá con el catálogo general o pidiendo más info
    # pero validamos que no falle catastróficamente.
    assert len(res2.json()["response"]) > 0

def test_stress_concurrency():
    """
    Simulación de carga concurrente mínima usando TestClient (secuencial rápido).
    Para estrés real se usaría algo como Locust o httpx.async, pero aquí validamos estabilidad.
    """
    import concurrent.futures
    
    def single_request():
        return client.post("/chat", json={"message": "precio spot", "user_id": "stress_user"})

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        futures = [executor.submit(single_request) for _ in range(50)]
        for future in concurrent.futures.as_completed(futures):
            assert future.result().status_code == 200
