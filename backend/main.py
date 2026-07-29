from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# -----------------------
# Pydantic Model
# -----------------------

class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "message": "Welcome to our AI Chatbot!"
    }


@app.get("/hello")
def hello():
    return {
        "message": "Hello world"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    return {
        "reply": f"You said: {request.message}"
    }