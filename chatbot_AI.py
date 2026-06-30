import streamlit as st
import time
from chatbot import system
from translator import translate_table_name
if "messages" not in st.session_state:
    st.session_state.messages=[]
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["text"])
prompt=st.chat_input("Enter your message")
if prompt:
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role":"user","text":prompt})
    if prompt.startswith("/translate"):
        description=prompt.replace("/translate","")
        reply=translate_table_name(description)
    else:
        reply=system(prompt)
    with st.chat_message("assistant"):
        placeholder=st.empty()
        text=""
        for word in reply.split():
            text+=word+" "
            time.sleep(0.05)
            placeholder.markdown(text+"▌")
        placeholder.markdown(text)
    st.session_state.messages.append({"role":"assistant","text":reply})