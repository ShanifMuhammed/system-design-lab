import asyncio
import sys
import time
import httpx

async def main(path, n):

    async with httpx.AsyncClient(
        base_url="http://127.0.0.1:8000",
        timeout=120
    ) as c:

        start = time.perf_counter()

        responses = await asyncio.gather(
            *(c.get(path) for _ in range(n))
        )

        elapsed = time.perf_counter() - start

    print(f"{path} n={n} time={elapsed:.2f}s rps={n/elapsed:.1f}")

asyncio.run(main(sys.argv[1], int(sys.argv[2])))