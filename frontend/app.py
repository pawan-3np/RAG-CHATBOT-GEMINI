import os
import streamlit as st 
import requests


API_URL = "http://localhost:8000/chat/"

st.set_page_config(page_title="RAG Chatbot", layout="centered")

st.title("RAG Chatbot")
st.caption("Ask anything !!!")
# with st.sidebar:
#     add_radio = st.radio(
       
#         st.file_uploader("Upload The File")
#     )


if "messages" not in st.session_state:
    st.session_state.message = []

    with st.form(key="chat_form", clear_on_submit=True):
        query  = st.text_input("You","")
        tag = st.text_input("Optional tag filter","")
        submitted = st.form_submit_button("Send")



if submitted and query:
    st.session_state.messages.append({"role":"user","content":query})

    try:
        response = requests.post(API_URL,json={"query":query,"tag":tag})
        response.raise_for_status()
        bot_reply = response.json().get("response","No response from backend.")
    except Exception as e:
        bot_reply = f"Error: {str(e)}"

    st.session_state.message.append({"role":"assistant","content":bot_reply})

for msg in st.session_state.message:
    if msg["role"] == "user":
        st.markdown(f"** You **{msg['content']}")
    else:
        st.markdown(f"*** Bot ** {msg['content']}")               
