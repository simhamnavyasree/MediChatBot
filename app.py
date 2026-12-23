
import streamlit as st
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


# Page configuration
st.set_page_config(
    page_title="MediChatBot",
    page_icon="🩺",
    layout="centered"
)

st.title("🩺 MediChatBot")
st.caption("Your AI-powered medical information assistant")

initialize_chat_history()


# Initialize the chatbot
@st.cache_resource
def initialize_chatbot():
    embedding_model = get_embedding_model()
    vector_store = connect_vector_store(embedding_model)
    llm = get_gemini_model()

    return create_rag_chain(vector_store, llm)


# Sidebar
with st.sidebar:
    st.header("MediChatBot")
    st.write("Ask questions about medical conditions.")

    if st.button("Clear Chat"):
        clear_chat_history()
        st.rerun()


# Display previous messages
for message in get_chat_history():
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# User input

# Voice input
st.subheader("🎙️ Voice Assistant")

selected_language = st.selectbox(
    "Choose your speaking language",
    ["English", "Telugu", "Hindi", "Kannada"]
)

audio_recording = st.audio_input("Record your question")

voice_question = None

if st.button("Convert Voice to Text"):
    if audio_recording is not None:
        with st.spinner("Recognizing your speech..."):
            voice_question = recognize_speech(
                audio_recording.getvalue(),
                selected_language
            )

        if voice_question and not voice_question.startswith(
            ("Sorry,", "Speech recognition", "Audio processing")
        ):
            st.success("Recognized: " + voice_question)
        else:
            st.warning(voice_question)
    else:
        st.warning("Please record your question first.")

# Text input
user_question = st.chat_input("Ask your medical question...")

# Use voice question if submitted
if voice_question and not voice_question.startswith(
    ("Sorry,", "Speech recognition", "Audio processing")
):
    user_question = voice_question


if user_question:
    is_valid, message = validate_user_input(user_question)

    if not is_valid:
        st.warning(message)

    else:
        add_message("user", user_question)

        with st.chat_message("user"):
            st.markdown(user_question)

        with st.chat_message("assistant"):
            with st.spinner("Finding relevant medical information..."):
                try:
                    rag_chain = initialize_chatbot()
                    response,sources = rag_chain(user_question,language=selected_language)

                    st.markdown(response)
                    add_message("assistant", response)
                    if sources:
                        with st.expander("📚 Sources used for this answer"):
                            for source in sources:
                                st.write(
                                    f"📄 {source['file']} — Page {source['page']}"
                                )

                    try:
                        answer_language = detect_language(response)
                        audio_response = text_to_speech(
                            response,
                            answer_language
                        )

                        st.audio(
                            audio_response.getvalue(),
                            format="audio/mp3"
                        )

                    except Exception:
                        logger.exception("Text-to-speech error")
                        st.warning("Unable to generate audio. Please try again.")
                    

                    # Explore More - External Resources
                    resources = get_external_resources(user_question)

                    if resources:
                        with st.expander(
                            "🌐 Explore More - Trusted Medical Resources"
                        ):
                            st.write(
                                "Want to learn more? "
                                "Explore these trusted medical sources:"
                            )

                            for resource in resources:
                                st.markdown(
                                    f"[{resource['name']}]"
                                    f"({resource['url']})"
                                )

                except Exception:
                    logger.exception("Error generating response")
                    st.error(
                        "Something went wrong. Please try again."
                    )
