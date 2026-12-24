import streamlit as st
from rag import ragbot


@st.cache_data
def get_answer(question):
    result, source = ragbot(question)
    return result, source


def application():
    st.title("RAG Chatbot")
    question = st.chat_input("Enter your query here")
    if question:
        with st.chat_message("user"):
            st.write(question)
        with st.spinner("Thinking..."):
            result, source = get_answer(question)
        with st.chat_message("assistant"):
            st.write(result)
        with st.expander("Sources"):
            st.write(sorted(source))


application()
