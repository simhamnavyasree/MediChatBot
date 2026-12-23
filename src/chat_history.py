
import streamlit as st


def initialize_chat_history():
    """
    Initialize chat history for the current session.
    """

    if "messages" not in st.session_state:
        st.session_state.messages = []


def add_message(role, content):
    """
    Add a message to the conversation history.
    """

    st.session_state.messages.append({
        "role": role,
        "content": content
    })


def get_chat_history():
    """
    Return the complete conversation history.
    """

    return st.session_state.messages


def clear_chat_history():
    """
    Clear the current conversation.
    """

    st.session_state.messages = []
