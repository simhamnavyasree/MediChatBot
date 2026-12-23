

import streamlit as st

from config import GOOGLE_API_KEY

from src.voice_input import recognize_speech
from src.voice_output import text_to_speech, detect_language
from src.embeddings import get_embedding_model
from src.vector_store import connect_vector_store
from src.gemini_llm import get_gemini_model
from src.rag_pipeline import create_rag_chain

from src.chat_history import (
    initialize_chat_history,
    add_message,
    get_chat_history,
    clear_chat_history
)

from src.external_resources import get_external_resources
from utils.validation import validate_user_input
from utils.logger import logger


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="MediChatBot",
    page_icon="🩺",
    layout="centered"
)


# --------------------------------------------------
# APP TITLE
# --------------------------------------------------

st.title("🩺 MediChatBot")
st.caption("Your AI-powered medical information assistant")


# --------------------------------------------------
# TEMPORARY GEMINI API KEY DIAGNOSTICS
# --------------------------------------------------

st.write("Gemini key loaded:", bool(GOOGLE_API_KEY))

st.write(
    "Gemini key length:",
    len(GOOGLE_API_KEY.strip()) if GOOGLE_API_KEY else 0
)

st.write(
    "Gemini key starts with AIza:",
    GOOGLE_API_KEY.strip().startswith("AIza") if GOOGLE_API_KEY else False
)


# --------------------------------------------------
# INITIALIZE CHAT HISTORY
# --------------------------------------------------

initialize_chat_history()


# --------------------------------------------------
# INITIALIZE CHATBOT
# --------------------------------------------------

@st.cache_resource
def initialize_chatbot():

    embeddings = get_embedding_model()

    vector_store = connect_vector_store(embeddings)

    llm = get_gemini_model()

    rag_chain = create_rag_chain(
        vector_store,
        llm
    )

    return rag_chain


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("⚙️ Settings")

    if st.button("🗑️ Clear Chat History"):
        clear_chat_history()
        st.rerun()


# --------------------------------------------------
# LANGUAGE SELECTION
# --------------------------------------------------

selected_language = st.selectbox(
    "🌐 Select your language",
    ["English", "Telugu", "Hindi", "Kannada"]
)


# --------------------------------------------------
# DISPLAY CHAT HISTORY
# --------------------------------------------------

chat_history = get_chat_history()

for message in chat_history:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# --------------------------------------------------
# VOICE INPUT
# --------------------------------------------------

st.subheader("🎤 Voice Input")

audio_value = st.audio_input("Record your question")

if audio_value:

    with st.spinner("Recognizing your speech..."):

        try:

            recognized_text = recognize_speech(
                audio_value,
                selected_language
            )

            if recognized_text:

                st.success("Recognized question:")
                st.write(recognized_text)

                st.session_state["voice_question"] = recognized_text

            else:

                st.warning("Could not recognize your speech. Please try again.")

        except Exception as e:

            logger.exception("Voice recognition error")
            st.error("Voice recognition failed.")
            st.exception(e)


# --------------------------------------------------
# TEXT / VOICE QUESTION
# --------------------------------------------------

voice_question = st.session_state.pop("voice_question", None)

user_question = st.chat_input("Ask your medical question...")

if voice_question:
    user_question = voice_question


# --------------------------------------------------
# GENERATE ANSWER
# --------------------------------------------------

if user_question:

    if not validate_user_input(user_question):

        st.warning("Please enter a valid medical question.")

    else:

        add_message("user", user_question)

        with st.chat_message("user"):
            st.markdown(user_question)

        with st.chat_message("assistant"):

            with st.spinner("Finding relevant medical information..."):

                try:

                    rag_chain = initialize_chatbot()

                    response, sources = rag_chain(
                        user_question,
                        language=selected_language
                    )

                    st.markdown(response)

                    add_message("assistant", response)

                    # SOURCES
                    if sources:

                        with st.expander("📚 Sources used for this answer"):

                            for source in sources:
                                st.write(f"📄 {source}")

                    # VOICE OUTPUT
                    answer_language = detect_language(response)

                    audio_response = text_to_speech(
                        response,
                        answer_language
                    )

                    st.audio(
                        audio_response,
                        format="audio/mp3"
                    )

                except Exception as e:

                    logger.exception("Error generating response")

                    st.error("Something went wrong while generating the answer.")

                    st.exception(e)


# --------------------------------------------------
# MEDICAL DISCLAIMER
# --------------------------------------------------

st.divider()

st.caption(
    "⚠️ MediChatBot provides educational medical information only. "
    "It is not a substitute for professional medical advice, diagnosis, or treatment."
)
