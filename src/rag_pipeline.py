
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from pathlib import Path


def create_rag_chain(vector_store, llm):

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 3}
    )

    translation_prompt = ChatPromptTemplate.from_template(
        """
        Translate the following medical question into English.
        Return ONLY the translated question.
        Do not answer the question.

        Question: {question}
        """
    )

    answer_prompt = ChatPromptTemplate.from_template(
        """
        You are MediChatBot, a friendly medical information assistant.

        Answer in the EXACT SAME LANGUAGE as the user's question.

        IMPORTANT:
        - Detect the language of the user's original question.
        - If the question is in Telugu, answer entirely in Telugu.
        - If the question is in Hindi, answer entirely in Hindi.
        - If the question is in Kannada, answer entirely in Kannada.
        - If the question is in English, answer entirely in English.
        - Do not answer in English just because the medical context is English.
        - Do not use the selected interface language to decide the answer language.

        Instructions:
        1. Use ONLY the medical context provided.
        2. Never invent medical facts or diagnoses.
        3. If the answer is not available in the context,
           say you do not have enough information.
        4. Do not say "Based on the provided medical context".
        5. Start directly with the answer.
        6. Use relevant emojis naturally.
        7. Include a medical safety reminder.

        Medical Context:
        {context}

        User Question:
        {question}

        Answer:
        """
    )

    def answer_question(question, language="English"):

        translation_chain = (
            translation_prompt | llm | StrOutputParser()
        )

        english_question = translation_chain.invoke({
            "question": question
        })

        documents = retriever.invoke(english_question)
        sources = []

        for document in documents:
            source_file = Path(
                document.metadata.get("source", "Unknown")
            ).name

            page_number = document.metadata.get("page")

            source_info = {
                "file": source_file,
                "page": page_number + 1 if page_number is not None else "Unknown"
            }

            if source_info not in sources:
                sources.append(source_info)

        context = "\n\n".join(
            document.page_content for document in documents
        )

        answer_chain = (
            answer_prompt | llm | StrOutputParser()
        )

        response = answer_chain.invoke({
            "context": context,
            "question": question,
            "language": language
        })

        return response,sources

    return answer_question
