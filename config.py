import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()


def get_setting(key, default=None):
    try:
        value = st.secrets.get(key)
        if value:
            return value
    except Exception:
        pass

    return os.getenv(key, default)


GOOGLE_API_KEY = get_setting("GOOGLE_API_KEY")
PINECONE_API_KEY = get_setting("PINECONE_API_KEY")
PINECONE_INDEX_NAME = get_setting(
    "PINECONE_INDEX_NAME",
    "medichatbot-vectors"
)

EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
TOP_K = 3
