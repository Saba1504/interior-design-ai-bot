
from fastapi import FastAPI
from app.session_manager import handle_message

app = FastAPI()

@app.post("/chat")
def chat(payload: dict):
    return {"reply": handle_message(payload["user_id"], payload["message"])}
