import os
from fastapi import FastAPI,Request
app = FastAPI()

@app.get("/")
def root():
    return {message:"hello"}

@app.get("/info")
def info(request:Request):
    return {
        "pid": os.getpid(),                  # server process
        "client_ip": request.client.host,
        "client_port": request.client.port,  # temporary port chosen by the OS
        "user_agent": request.headers.get("user-agent"),
    }