import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

st.set_page_config(page_title="AI ChatBot", page_icon="🤖", layout="centered")

st.markdown(
    """
    <style>
    .header {
        background: linear-gradient(135deg, #6366f1, #a855f7, #ec4899);
        padding: 1.6rem;
        border-radius: 18px;
        text-align: center;
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 24px rgba(139, 92, 246, 0.35);
    }
    .header h1 { color: white; font-size: 2rem; margin: 0; padding: 0; }
    .header p { color: rgba(255, 255, 255, 0.85); margin: 0.3rem 0 0; }
    [data-testid="stChatMessage"] {
        background: rgba(139, 92, 246, 0.08);
        border: 1px solid rgba(139, 92, 246, 0.25);
        border-radius: 16px;
        padding: 1rem;
    }
    [data-testid="stChatInput"] > div { border-radius: 24px; }
    </style>
    <div class="header">
        <h1>🤖 AI ChatBot</h1>
        <p>Powered by GPT-OSS 120B on Groq</p>
    </div>
    """,
    unsafe_allow_html=True,
)

model = init_chat_model("groq:openai/gpt-oss-120b")

system_msg = (
    "system",
    "Answer in a single, clean plain-text paragraph. Do not use markdown, bullet points, headings, bold text, or tables.",
)

# Streamlit reruns the script on every message, so history lives in session_state
if "history" not in st.session_state:
    st.session_state.history = [system_msg]
history = st.session_state.history

AVATARS = {"user": "🧑‍💻", "assistant": "🤖"}

# Show earlier turns (skip the system message)
for role, content in history[1:]:
    with st.chat_message(role, avatar=AVATARS[role]):
        st.markdown(content)

if user_input := st.chat_input("Type your message..."):
    history.append(("user", user_input))
    with st.chat_message("user", avatar=AVATARS["user"]):
        st.markdown(user_input)

    with st.chat_message("assistant", avatar=AVATARS["assistant"]):
        with st.spinner("Thinking..."):
            response = model.invoke(history)
        st.markdown(response.content)

    # Save the bot's reply so it remembers earlier turns
    history.append(("assistant", response.content))
