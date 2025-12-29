import os
import dotenv
import streamlit as st 
import langchain
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv 
load_dotenv()
import langchain_core
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts import SystemMessagePromptTemplate,HumanMessagePromptTemplate,AIMessagePromptTemplate

st.write("Welcome to the Machine learning AI Mentor \n\nI am your domain-specific mentor for Machine learning.\n\nAsk me anything related to Machine learning.")


system_message = SystemMessagePromptTemplate.from_template(
    "You are a machine learning expert. ONLY answer questions about machine learning. "
    "For any other topic say: "
    "'I don't know about this topic, please ask the doubt only in machine learning.'")

human_message = HumanMessagePromptTemplate.from_template("{data}")

os.environ["GOOGLE_API_KEY"] = os.getenv("gak")
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

if "conver4" not in st.session_state:
    st.session_state.conver4 = []


for msg in st.session_state.conver4:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])


user_data = st.chat_input("Ask a question")

if user_data:
    
    st.session_state.conver4.append({
        "role": "user",
        "content": user_data})

    with st.chat_message("user"):
        st.write(user_data)

    
    sys_msg = system_message.format()
    hum_msg = human_message.format(data=user_data)

    
    response = model.invoke([sys_msg, hum_msg])

    
    st.session_state.conver4.append({
        "role": "assistant",
        "content": response.content
    })

    with st.chat_message("assistant"):
        st.write(response.content)

    
    if user_data.lower() == "bye":
        st.session_state.conver4 = []
        st.rerun()


def messages_to_txt(messages):
    text = ""
    for msg in messages:
        role = "User" if msg["role"] == "user" else "Assistant"
        text += f"{role}: {msg['content']}\n\n"
    return text


if st.session_state.conver4:
    st.download_button(
        label="📥 Download Chat (TXT)",
        data=messages_to_txt(st.session_state.conver4),
        file_name="sql_chat.txt",
        mime="text/plain"
    )
