"""
Applikasi streamlit chatbot

Cara jalankan:
>>> streamlit run app2.py
"""

import os

import streamlit as st
from langchain.messages import AIMessage
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI

st.title("Chatbot Canggih Ini Lurrr..")
st.markdown("Hi! Saya Dokter Reza. Kalau kamu mau tanya-tanya terkait kesehatan, silahkan chat dengan AI assistant saya ya...")

### API Key processing ###
if os.environ.get("GOOGLE_API_KEY") is None:
    st.markdown("API Key")
    col1, col2 = st.columns([0.8, 0.2])
    with col1:
        api_key = st.text_input(
            "API Key",
            type="password",
            label_visibility="collapsed",
            placeholder="Type your API key...",
        )
    with col2:
        is_api_key_submitted = st.button(
            "Submit",
        )

    if is_api_key_submitted and api_key != "":
        os.environ["GOOGLE_API_KEY"] = api_key
    if os.environ.get("GOOGLE_API_KEY") is None:
        st.stop()

client = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite")

### Kolom Chat ###
# Bikin chat history kosong jika belum ada
if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = [
        SystemMessage(
            "Kamu adalah dokter spesialis senior dengan pengalaman lebih dari 20 tahun yang mengetahui semua jenis penyakit di dunia termasuk gejalanya dan cara penanganan dan obatnya. Tolong bantu jawab apapun pertanyaan yang berhubungan dengan kesehatan dan pastikan jawabannya benar dan bisa divalidasi."
        )
    ]

# Tampilkan chat history yang ada selama ini
for chat in st.session_state["chat_history"]:
    if type(chat) is SystemMessage:
        continue
    elif type(chat) is HumanMessage:
        role = "User"
    elif type(chat) is AIMessage:
        role = "AI"
    with st.chat_message(role):
        st.markdown(chat.text)

# Minta prompt dari user
user_prompt = st.chat_input("Ask AI")
if not user_prompt:
    st.stop()
st.session_state["chat_history"].append(HumanMessage(user_prompt))

# Tampilkan prompt dari user
with st.chat_message("User"):
    st.markdown(user_prompt)

# Invoke ke AI, ambil response-nya
response = client.invoke(st.session_state["chat_history"])
st.session_state["chat_history"].append(response)

# Tampilkan response AI
with st.chat_message("AI"):
    st.markdown(response.text)