
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Mini Status API")

@app.get("/")
def home():
    return {
        "message": "Welcome to Mini Status API!"
    }

# class UserInput(BaseModel):
#     name: str

# @app.post("/greet")
# def greet_user(user: UserInput):
#     message = f"Hello, {user.name}!"
    
#     # Print to the server console/terminal
#     print(message)
    
#     # Return the greeting as a JSON response
#     return {"message": message}/

@app.get("/hello")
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

