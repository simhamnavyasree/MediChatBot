
from langchain_google_genai import ChatGoogleGenerativeAI
from tomlkit import key
from config import GOOGLE_API_KEY


def get_gemini_model():
    """
    Initialize the Gemini language model.
    """

    if not GOOGLE_API_KEY:
        raise ValueError("Google API key is missing.")

    key = GOOGLE_API_KEY.strip()

    print("Gemini key loaded:", bool(key))
    print("Gemini key length:", len(key))
    print("Gemini key format valid:", key.startswith("AIza"))

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=key,

    
    )

    return llm
