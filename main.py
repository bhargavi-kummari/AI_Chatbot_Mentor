import streamlit as st
st.title("👋 Welcome to AI Chatbot Mentor")
st.write(" Your personalized AI learning assistant")

page = {
    "Python": "pages/python.py",
    "SQL": "pages/sql.py",
    "Power BI": "pages/powerbi.py",
    "Exploratory Data Analysis (EDA)":"pages/EDA.py",
    "Machine Learning (ML)":"pages/machine_learning.py",
    "Deep Learning (DL)":"pages/deep_learning.py",
    "Generative AI":"pages/generative_ai.py",
    "Agentic AI":"pages/agentic_ai.py"}
selection = st.selectbox(
    "Select a module to start your mentoring journey :",
    options=list(page.keys()),
    index=None)
if selection:
    if st.button("submit"):
        st.switch_page(page[selection])
        st.write({options})