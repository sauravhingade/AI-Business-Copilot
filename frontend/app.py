import streamlit as st
import requests
import time

# ─────────────────────────────
# CONFIG
# ─────────────────────────────
API_URL = "https://ai-business-copilot-yt92.onrender.com/chat"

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

    payload = {"message": user_input, "session_id": st.session_state.session_id}

    with st.chat_message("assistant"):
        with st.spinner("🤖 Thinking..."):
            try:
                res = requests.post(
                    API_URL,
                    json=payload,
                    timeout=120,  # ✅ 2 min timeout for Render cold start
                )

                # ✅ Debug info — shows in terminal
                print(f"\n─── DEBUG ───")
                print(f"Status Code : {res.status_code}")
                print(f"Raw Response: {res.text}")
                print(f"─────────────\n")

                # ✅ Show debug in UI too (remove after fixing)
                # st.caption(f"Status: {res.status_code} | Response: {res.text[:200]}")

                if res.status_code == 200:
                    data = res.json()
                    bot_reply = data.get("response", "No response from server")
                    st.session_state.session_id = data.get("session_id")
                else:
                    bot_reply = f"Server Error {res.status_code}: {res.text}"

            except requests.exceptions.Timeout:
                bot_reply = "Request timed out. Render server may be waking up. Please try again in 30 seconds."

            except requests.exceptions.ConnectionError:
                bot_reply = (
                    "Cannot connect to server. Check if Render service is running."
                )

            except Exception as e:
                bot_reply = f"Unexpected Error: {str(e)}"

        # ─────────────────────────
        # TYPING EFFECT
        # ─────────────────────────
        response_placeholder = st.empty()
        lines = bot_reply.split("\n")
        full_text = ""

        for line in lines:
            full_text += line + "\n"
            response_placeholder.markdown(full_text)
            time.sleep(0.05)

    # Save assistant response
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
