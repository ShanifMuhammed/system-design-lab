import os
import asyncio
import time
from fastapi import FastAPI,Request
app = FastAPI()

@app.get("/")
def root():
    return {"message":"hello"}

@app.get("/info")
def info(request:Request):
    return {
        "pid": os.getpid(),                  # server process
        "client_ip": request.client.host,
        "client_port": request.client.port,  # temporary port chosen by the OS
        "user_agent": request.headers.get("user-agent"),
    }

def burn_cpu():
    return sum(i * i for i in range(5_000_000))

@app.get("/io/blocking")
async def io_blocking():
    time.sleep(1)
    return {"pid" : os.getpid()}

@app.get("/io/sync")
def io_sync():
    time.sleep(1)            
    return {"pid": os.getpid()}

@app.get("/io/async")
async def io_async():
    await asyncio.sleep(1)   
    return {"pid": os.getpid()}

@app.get("/cpu/sync")
def cpu_sync():
    burn_cpu()
    return {"pid": os.getpid()}

@app.get("/cpu/async")
async def cpu_async():
    burn_cpu()               
    return {"pid": os.getpid()}

@app.get("/work")
def work():
    sum(i*i for i in range(200_000))
    return {"pid" : os.getpid()}