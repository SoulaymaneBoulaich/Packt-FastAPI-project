
import asyncio
from rich import print
import time


async def endpoint(route: str) -> str:
    print(f">> handling {route}")

    #emulate database delay
    await asyncio.sleep(1)

    print(f"<< finished handling {route}")
    return route



async def server():
    tests = (
        "GET /shipment?id=1",
        "PATCH /shipment?id=4",
        "GET /shipment?id=3"
    )
    start = time.perf_counter() #perf_counter: gives us the most accurate time measurement for short durations
    
    async with asyncio.TaskGroup() as task_group:
        tasks = [task_group.create_task(endpoint(route)) for route in tests]
        p = [print(f"Response_{x}:", await tasks[x]) for x in range(len(tasks))]
    
    end = time.perf_counter()

    print(f"Total time taken: {end - start:.2f} seconds")

asyncio.run(
    server()
    )