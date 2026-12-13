
from fastapi import FastAPI

app = FastAPI(title="Mini Status API")

@app.get("/")
def home():
    return {
        "message": "Welcome to Mini Status API!"
    }

@app.post("/hello")
def hello():
    return {
        "message": "Hello Team!"
    }

@app.get("/health")
def health():
    return {
        "status": "ok",
        "message": "Application is healthy"
    }

