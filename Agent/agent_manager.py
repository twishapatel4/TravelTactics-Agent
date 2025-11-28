import asyncio
import httpx
from config import AGENTS

async def send_task(agent_url, task_data):
    async with httpx.AsyncClient() as client:
        response = await client.post(f"{agent_url}/process", json=task_data)
        return response.json()

async def delegate_task(task):
    results = await asyncio.gather(
        send_task(AGENTS["HotelAgent"], {"task": task}),
    )
    return results
