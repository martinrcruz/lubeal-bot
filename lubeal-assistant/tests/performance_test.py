import time
import httpx
import asyncio
from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

async def measure_latency(message):
    start_time = time.perf_counter()
    response = client.post("/chat", json={"message": message, "user_id": "perf_test_user"})
    end_time = time.perf_counter()
    return end_time - start_time

async def run_perf_test(num_requests=100):
    messages = [
        "hola, tenes dicroicas?",
        "busco un aplique moderno",
        "donde queda el local?",
        "cuanto sale el spot konus?",
        "tenes stock de lamparas led?"
    ]
    
    print(f"Iniciando prueba de rendimiento con {num_requests} peticiones...")
    latencies = []
    
    for i in range(num_requests):
        msg = messages[i % len(messages)]
        latency = await measure_latency(msg)
        latencies.append(latency)
        if (i + 1) % 20 == 0:
            print(f"Completadas {i + 1}/{num_requests} peticiones...")
            
    avg_latency = sum(latencies) / len(latencies)
    max_latency = max(latencies)
    min_latency = min(latencies)
    
    print("\n--- Resultados de Rendimiento ---")
    print(f"Latencia Promedio: {avg_latency:.4f} segundos")
    print(f"Latencia Máxima: {max_latency:.4f} segundos")
    print(f"Latencia Mínima: {min_latency:.4f} segundos")
    print(f"Requests per second (estimado): {1/avg_latency:.2f} req/s")
    print("---------------------------------\n")

if __name__ == "__main__":
    asyncio.run(run_perf_test(100))
