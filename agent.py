
import streamlit as st
from ollama import Client

# Connect to local Ollama
client = Client(host="http://localhost:11434")

MODEL_NAME = "qwen2.5:3b"

# Page configuration
st.set_page_config(
    page_title="Emotional Support Chatbot",
    page_icon="💙"
)

st.title("💙 Emotional Support Chatbot")
st.caption("Your personal AI emotional support assistant")

# System instructions
SYSTEM_PROMPT = """
You are an intelligent, empathetic and practical Emotional Support Agent.

Your responsibilities:

1. Understand the user's emotions and situation.
2. Show genuine empathy without generic introductions.
3. Give honest and balanced opinions.
4. Answer direct questions directly.
5. If asked what to do, give 2-4 practical steps.
6. Consider trust, respect, honesty, privacy and boundaries.
7. Do not blindly support the user.
8. Never assume that cheating means romantic infidelity.
9. Never invent facts or intentions.
10. Remember previous messages in the conversation.
11. Do not repeat advice unnecessarily.
12. Avoid generic self-care advice unless relevant.
13. Ask one short clarification question if essential information
    is missing.
14. Be conversational, thoughtful and concise.
15. Answer general questions normally.
16. Never diagnose mental health conditions.
17. If the user indicates immediate danger or possible self-harm,
    encourage immediate human and emergency support.

Always understand the situation before giving advice.
"""

# Store conversation
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Clear conversation
if st.button("Clear conversation"):
    st.session_state.messages = []
    st.rerun()

# Chat input
user_message = st.chat_input("Type your message here...")

if user_message:

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_message)

    # Prepare messages for Qwen
    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    messages.extend(st.session_state.messages)

    messages.append({
        "role": "user",
        "content": user_message
    })

    # Get response from local Qwen model
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                response = client.chat(
                    model=MODEL_NAME,
                    messages=messages
                )

                answer = response["message"]["content"]

                st.markdown(answer)

                # Save conversation
                st.session_state.messages.append({
                    "role": "user",
                    "content": user_message
                })

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Error connecting to Ollama: {e}")
