
from src.document_loader import load_medical_documents
from src.text_splitter import split_documents
from src.embeddings import get_embedding_model
from src.vector_store import create_vector_store


def main():
    print("Step 1: Loading medical PDF...")
    documents = load_medical_documents()

    print("\nStep 2: Splitting medical documents...")
    chunks = split_documents(documents)

    print("\nStep 3: Loading Hugging Face embedding model...")
    embedding_model = get_embedding_model()

    print("\nStep 4: Uploading medical knowledge to Pinecone...")
    create_vector_store(chunks, embedding_model)

    print("\nMedical knowledge uploaded successfully!")


if __name__ == "__main__":
    main()
