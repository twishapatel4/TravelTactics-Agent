import httpx

class A2AClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    async def run(self, text: str):
        async with httpx.AsyncClient(timeout=90) as client:
            payload = {"input_text": text}
            r = await client.post(f"{self.base_url}/run", json=payload)
            r.raise_for_status()
            return r.json()["output"]

# agent endpoints
places_agent = A2AClient("http://localhost:8003")
hotel_agent = A2AClient("http://localhost:8002")
flight_agent = A2AClient("http://localhost:8001")
