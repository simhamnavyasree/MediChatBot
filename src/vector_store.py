
from langchain_pinecone import PineconeVectorStore
from config import PINECONE_API_KEY, PINECONE_INDEX_NAME


def create_vector_store(chunks, embedding_model):
    """
    Store document chunks and their embeddings in Pinecone.
    """

    if not PINECONE_API_KEY:
        raise ValueError("Pinecone API key is missing.")

    vector_store = PineconeVectorStore.from_documents(
        documents=chunks,
        embedding=embedding_model,
        index_name=PINECONE_INDEX_NAME
    )

    print("Medical documents stored in Pinecone successfully!")

    return vector_store


def connect_vector_store(embedding_model):
    """
    Connect to an existing Pinecone index.
    """

    if not PINECONE_API_KEY:
        raise ValueError("Pinecone API key is missing.")

    vector_store = PineconeVectorStore(
        index_name=PINECONE_INDEX_NAME,
        embedding=embedding_model
    )

    return vector_store
