#!/usr/bin/env python
# coding: utf-8

# In[1]:


import streamlit as st
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Personality ChatBot",
    page_icon="🤖",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp{
background: linear-gradient(135deg,#0f172a,#1e293b,#312e81);
background-size: cover;
}

.main-title{
text-align:center;
font-size:50px;
font-weight:bold;
color:white;
margin-top:10px;
}

.subtitle{
text-align:center;
font-size:20px;
color:#d1d5db;
margin-bottom:20px;
}

.chat-box{
background: rgba(255,255,255,0.1);
backdrop-filter: blur(15px);
padding:20px;
border-radius:20px;
border:1px solid rgba(255,255,255,0.2);
}

.mode-title{
font-size:25px;
font-weight:bold;
color:white;
}

.user-msg{
background:#2563eb;
padding:12px;
border-radius:12px;
margin:8px 0;
color:white;
}

.bot-msg{
background:#10b981;
padding:12px;
border-radius:12px;
margin:8px 0;
color:white;
}

.stButton>button{
width:100%;
height:55px;
font-size:18px;
font-weight:bold;
border-radius:12px;
border:none;
background:linear-gradient(90deg,#6366f1,#8b5cf6);
color:white;
}

.stButton>button:hover{
transform:scale(1.03);
transition:0.3s;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.markdown(
    "<div class='main-title'>🤖 AI Personality ChatBot</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Choose a personality and start chatting</div>",
    unsafe_allow_html=True
)

st.image(
    "https://images.unsplash.com/photo-1677442136019-21780ecad995",
    use_container_width=True
)

# ---------------- MODEL ----------------

model = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.7
)

# ---------------- SESSION ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "mode" not in st.session_state:
    st.session_state.mode = None

# ---------------- MODE SELECTION ----------------

st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("😊 Happy Mode"):
        st.session_state.mode = (
            "You are a happy AI agent. "
            "Your responses are joyful, positive and energetic."
        )

with col2:
    if st.button("😢 Sad Mode"):
        st.session_state.mode = (
            "You are a sad AI agent. "
            "Your responses are emotional and depressed."
        )

with col3:
    if st.button("❤️ Romantic Mode"):
        st.session_state.mode = (
            "You are a romantic AI agent. "
            "Your responses are lovely, caring and romantic."
        )

# ---------------- CHAT UI ----------------

if st.session_state.mode:

    st.markdown("---")

    user_input = st.chat_input("Type your message...")

    if user_input:

        if len(st.session_state.messages) == 0:
            st.session_state.messages.append(
                SystemMessage(content=st.session_state.mode)
            )

        st.session_state.messages.append(
            HumanMessage(content=user_input)
        )

        response = model.invoke(st.session_state.messages)

        st.session_state.messages.append(
            AIMessage(content=response.content)
        )

    st.markdown("<div class='chat-box'>", unsafe_allow_html=True)

    for msg in st.session_state.messages:

        if isinstance(msg, HumanMessage):
            st.markdown(
                f"<div class='user-msg'>👤 {msg.content}</div>",
                unsafe_allow_html=True
            )

        elif isinstance(msg, AIMessage):
            st.markdown(
                f"<div class='bot-msg'>🤖 {msg.content}</div>",
                unsafe_allow_html=True
            )

    st.markdown("</div>", unsafe_allow_html=True)

else:
    st.info("Select a personality mode to start chatting.")



# In[ ]:




