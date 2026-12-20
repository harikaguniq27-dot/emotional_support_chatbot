
import streamlit as st
from langchain_groq import ChatGroq
import os

st.set_page_config(
    page_title="Emotional Support Chatbot",
    page_icon="💙"
)

st.title("💙 Emotional Support Chatbot")
st.write("A safe space to share your thoughts and feelings.")

# Connect to Groq
api_key = st.secrets.get("GROQ_API_KEY", os.getenv("GROQ_API_KEY"))

if not api_key:
    st.error("Groq API key is missing. Please configure it in Streamlit Secrets.")
    st.stop()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    groq_api_key=api_key,
    temperature=0.5
)

SYSTEM_PROMPT = """
You are a compassionate and thoughtful emotional support assistant.

1. Understand the user's emotions and situation.
2. Listen carefully and avoid making assumptions.
3. Give honest, balanced and practical suggestions.
4. Avoid generic or repetitive responses.
5. Ask thoughtful questions when more context is needed.
6. Never judge or blame the user.
7. If someone may be in immediate danger or considering self-harm,
   encourage them to contact emergency services or a trusted person.
8. Be warm, clear and concise.
"""

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Share what's on your mind...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    conversation = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ] + st.session_state.messages

    try:
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = llm.invoke(conversation)
                answer = response.content
                st.markdown(answer)

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

    except Exception as e:
        st.error(f"Something went wrong: {e}")
