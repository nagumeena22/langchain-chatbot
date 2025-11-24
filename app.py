import streamlit as st

# ---------- Page Configuration ----------
st.set_page_config(
    page_title="AI Chatbot by Uday",
    page_icon="🤖",
    layout="centered"
)

# ---------- Custom CSS Styling ----------
st.markdown("""
    <style>
        body {
            background-color: #0e1117;
            color: white;
        }
        .chatbox {
            background: #1f2937;
            padding: 20px;
            border-radius: 20px;
            box-shadow: 0px 0px 20px rgba(0,255,255,0.1);
            margin-top: 20px;
        }
        .title {
            font-size: 40px;
            font-weight: bold;
            text-align: center;
            color: cyan;
        }
        .subtitle {
            text-align: center;
            font-size: 16px;
            color: #9ca3af;
            margin-bottom: 30px;
        }
        .user-input {
            border-radius: 12px !important;
        }
        .response-box {
            background: light blue;
            padding: 15px;
            border-radius: 15px;
            margin-top: 15px;
            border-left: 4px solid cyan;
        }
        footer {
            text-align: center;
            font-size: 12px;
            color: #6b7280;
            margin-top: 30px;
        }
    </style>
""", unsafe_allow_html=True)

# ---------- Header ----------
st.markdown('<div class="title">🤖 AI Chatbot Assistant</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Built with LangChain + Ollama + Streamlit</div>', unsafe_allow_html=True)

# ---------- Input Section ----------
with st.container():
    st.markdown('<div class="chatbox">', unsafe_allow_html=True)

    input_txt = st.text_input(
        "💬 Ask anything from AI:",
        placeholder="Type your question here...",
        key="user_input"
    )

    send = st.button("🚀 Send Message")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------- Your ORIGINAL Backend (UNCHANGED) ----------
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant."),
    ("user", "user query: {query}")
])

llm = Ollama(model="tinyllama")  # CPU by default
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

# ---------- Response UI ----------
if send and input_txt:
    with st.spinner("🤖 AI is thinking..."):
        reply = chain.invoke({"query": input_txt})

    st.markdown(f"""
        <div class="response-box">
            <strong>🧠 AI Response:</strong><br><br>
            {reply}
        </div>
    """, unsafe_allow_html=True)

# ---------- Footer ----------
st.markdown("""
    <footer>
        Built by Nagumeena Udayappan 🚀 | Powered by LangChain + Ollama (CPU Mode)
    </footer>
""", unsafe_allow_html=True)
