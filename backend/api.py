from fastapi import FastAPI
from pydantic import BaseModel
import uuid
from backend.agent.agent import get_agent
from typing import Optional

# init app
app = FastAPI()


# defind request model for validation


class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None


# init agent
agent = get_agent()

# store sessions
sessions = {}


@app.post("/chat")
def chat(request: ChatRequest):
    try:
        # session management
        if request.session_id and request.session_id in sessions:
            session_id = request.session_id
        else:
            session_id = str(uuid.uuid4())
            sessions[session_id] = session_id
        config = {"configurable": {"thread_id": session_id}}

        # call agent
        response = agent.invoke(
            {"messages": [{"role": "user", "content": request.message}]}, config=config
        )

        answer = response["messages"][-1].content
        return {"response": answer, "session_id": session_id}
    except Exception as e:
        return {"error": str(e)}


# health check
@app.get("/")
def home():
    return {"message": "AI Copilot API is running 🚀"}
