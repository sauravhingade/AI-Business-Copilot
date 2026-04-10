import streamlit as st
import requests
import time

# ─────────────────────────────
# CONFIG
# ─────────────────────────────
API_URL = "http://localhost:8000/chat"

st.set_page_config(page_title="AI Business Copilot", layout="centered")

st.title("🤖 AI Business Copilot")
st.caption("Analyze sales, orders, and business performance using AI")


# ─────────────────────────────
# SESSION STATE
# ─────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

if "session_id" not in st.session_state:
    st.session_state.session_id = None

# ─────────────────────────────
# DISPLAY CHAT HISTORY
# ─────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ─────────────────────────────
# USER INPUT
# ─────────────────────────────
user_input = st.chat_input("Ask something...")

if user_input:
    # Save & show user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    # ─────────────────────────
    # CALL FASTAPI WITH LOADING
    # ─────────────────────────
    payload = {"message": user_input, "session_id": st.session_state.session_id}

    with st.chat_message("assistant"):
        with st.spinner("🤖 Thinking..."):
            try:
                res = requests.post(API_URL, json=payload)
                data = res.json()

                bot_reply = data.get("response", "Error occurred")
                st.session_state.session_id = data.get("session_id")

            except Exception as e:
                bot_reply = f"API Error: {str(e)}"

        # ─────────────────────────
        # CLEAN TYPING EFFECT (LINE-BASED)
        # ─────────────────────────
        response_placeholder = st.empty()
        lines = bot_reply.split("\n")
        full_text = ""

        for line in lines:
            full_text += line + "\n"
            response_placeholder.markdown(full_text)
            time.sleep(0.08)

    # Save assistant response
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
