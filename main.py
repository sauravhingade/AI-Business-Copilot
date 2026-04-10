from backend.agent.agent import get_agent
import uuid

# ─────────────────────────────────────────
# Generate ONE session ID when app starts
# This stays same for entire conversation
# ─────────────────────────────────────────

SESSION_ID = str(uuid.uuid4())

agent = get_agent()

# Config built once — reused every message
config = {"configurable": {"thread_id": SESSION_ID}}

while True:
    q = input("------\nAsk : ")
    response = agent.invoke(
        {"messages": [{"role": "user", "content": q}]},
        config=config,  # same config every time
    )

    print("\nAnswer : ", response["messages"][-1].content)
