# 🩺 MediChatBot – AI-Powered Healthcare Assistant

An AI-powered healthcare information assistant that uses Retrieval-Augmented Generation (RAG) to provide relevant medical information from a curated medical knowledge base.

## 📌 Project Overview

MediChatBot is a multilingual AI healthcare assistant developed using Python and Streamlit. It combines Google's Gemini LLM, Pinecone vector database, and Hugging Face embeddings to retrieve relevant medical information and generate context-aware responses.

Users can interact with the chatbot through text or voice in English, Telugu, Hindi, and Kannada.

## 🎯 Objectives

- Provide accessible medical information through conversational AI.
- Retrieve relevant information from a medical PDF knowledge base.
- Generate context-aware responses using RAG.
- Support multilingual text and voice interactions.
- Display source references for retrieved information.

## ✨ Key Features

- **Retrieval-Augmented Generation:** Retrieves relevant medical content before generating answers.
- **Multilingual Support:** English, Telugu, Hindi, and Kannada.
- **Voice Input:** Allows users to ask questions through speech.
- **Voice Output:** Converts generated responses into speech.
- **Context-Aware Responses:** Uses retrieved medical information to answer questions.
- **Source References:** Displays the source document and page information.
- **Chat History:** Maintains conversation history during the session.
- **Medical Disclaimer:** Reminds users that the chatbot does not replace professional medical advice.

## 🛠️ Technologies Used

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM | Google Gemini |
| Embeddings | Hugging Face Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | Pinecone |
| RAG Framework | LangChain |
| PDF Processing | PyPDF |
| Speech Recognition | SpeechRecognition |
| Text-to-Speech | gTTS |
| Deployment | Streamlit Community Cloud |
| Version Control | Git and GitHub |

## 🧠 System Architecture


```mermaid
flowchart TB
    A["Medical PDF"] --> B["Document Loader"]
    B --> C["Text Splitter"]
    C --> D["Hugging Face Embeddings"]
    D --> E[("Pinecone Vector Database")]

    U["User"] --> UI["Streamlit Interface"]
    UI --> Q["Text / Voice Input"]
    Q --> L["Language Handling"]
    L --> EMB["Question Embedding"]
    EMB --> R["Retrieve Top 3 Chunks"]
    E --> R
    R --> G["Google Gemini LLM"]
    L --> G
    G --> ANS["Multilingual Answer"]
    ANS --> SRC["Source References"]
    ANS --> TTS["gTTS Voice Output"]
    SRC --> OUT["Final Response"]
    TTS --> OUT
    OUT --> UI
```

## 📚 Medical Knowledge Base



The project uses a medical PDF knowledge base generated from MedlinePlus health topic information.

The PDF contains information covering 1,017 health topics across approximately 465 pages.

The document is split into smaller chunks and converted into vector embeddings before being stored in Pinecone.

## 📂 Project Structure

```text
MediChatBot/
│
├── src/
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── gemini_llm.py
│   ├── rag_pipeline.py
│   ├── chat_history.py
│   ├── external_resources.py
│   ├── voice_input.py
│   └── voice_output.py
│
├── utils/
│   ├── validation.py
│   └── logger.py
│
├── app.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
├── create_medical_pdf.py
├── create_pinecone_index.py
└── ingest_documents.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/simhamnavyasree/MediChatBot.git
cd MediChatBot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root and add:

```env
GOOGLE_API_KEY=your_google_api_key
PINECONE_API_KEY=your_pinecone_api_key
PINECONE_INDEX_NAME=medichatbot-vectors
```

Never upload your actual `.env` file or API keys to GitHub.

### 6. Prepare the vector database

If setting up the project from scratch, create the Pinecone index and ingest the medical PDF knowledge base using the provided scripts.

```bash
python create_pinecone_index.py
python ingest_documents.py
```

### 7. Run the application

```bash
streamlit run app.py
```

## 🚀 Deployment

The application is deployed using Streamlit Community Cloud.

API credentials are configured through Streamlit application secrets.

## 🔮 Future Enhancements

- Expand the medical knowledge base.
- Improve conversational memory.
- Add additional regional languages.
- Enhance medical source verification.
- Improve retrieval accuracy and evaluation.

## ⚠️ Disclaimer

MediChatBot is intended for educational and informational purposes only. It does not provide medical diagnosis or treatment and is not a substitute for consultation with qualified healthcare professionals.

## 👩‍💻 Developer

**Simham Navya Sree**

GitHub: https://github.com/simhamnavyasree/MediChatBot