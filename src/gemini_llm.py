
from langchain_google_genai import ChatGoogleGenerativeAI
from config import GOOGLE_API_KEY


def get_gemini_model():
    """
    Initialize the Gemini language model.
    """

    if not GOOGLE_API_KEY:
        raise ValueError("Google API key is missing.")

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=GOOGLE_API_KEY,

    
    )

    return llm
