import asyncio
from agent_manager import delegate_task

async def main():
    task = "Analyze this data"
    results = await delegate_task(task)
    for idx, res in enumerate(results, start=1):
        print(f"Agent{idx} result: {res['result']}")

if __name__ == "__main__":
    asyncio.run(main())
