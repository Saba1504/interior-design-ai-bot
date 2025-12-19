
from datetime import datetime

SESSIONS = {}

def handle_message(user_id, message):
    session = SESSIONS.get(user_id)
    if not session:
        session = {"context": {}, "last_active": datetime.now()}
        SESSIONS[user_id] = session
    session["last_active"] = datetime.now()
    return f"Aira: I understand you said '{message}'. Let's design your space."
