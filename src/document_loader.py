
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader


def load_medical_documents(folder_path="data/medical_pdfs"):
    """
    Load all preloaded medical PDF documents.
    """

    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError(
            f"PDF folder not found: {folder}"
        )

    pdf_files = list(folder.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            "No medical PDF files found in data/medical_pdfs."
        )

    documents = []

    for pdf_file in pdf_files:
        print(f"Loading: {pdf_file.name}")

        loader = PyPDFLoader(str(pdf_file))
        pages = loader.load()

        documents.extend(pages)

    print(f"Total pages loaded: {len(documents)}")

    return documents
