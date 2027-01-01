import socket
import os
from fastapi import FastAPI

app = FastAPI()

INSTANCE_ID = os.getenv("INSTANCE_ID", socket.gethostname())
counter = 0

@app.get("/counter")
async def read_counter():
    return {"instance": INSTANCE_ID, "count": counter}

@app.post("/counter")
async def increment():
    global counter
    counter += 1
    return {"instance": INSTANCE_ID, "count": counter}