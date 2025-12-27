"""
Question-answering chain utilities using LangChain.
"""

from langchain_community.chat_models import ChatOpenAI
from langchain_community.chains import load_qa_chain
from config import OPENAI_API_KEY, CHAT_MODEL, TEMPERATURE, CHAIN_TYPE


def generate_answer(documents, question):
    """
    Generate an answer to a question based on relevant documents.

    Args:
        documents (list): List of relevant document chunks
        question (str): User's question

    Returns:
        str: Generated answer
    """
    llm = ChatOpenAI(
        api_key=OPENAI_API_KEY,
        model=CHAT_MODEL,
        temperature=TEMPERATURE
    )
    chain = load_qa_chain(llm, chain_type=CHAIN_TYPE)

    response = chain.run(input_documents=documents, question=question)

    return response
