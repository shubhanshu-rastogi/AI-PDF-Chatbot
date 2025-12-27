"""
Vector store utilities for document embeddings and similarity search.
"""

from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OpenAIEmbeddings
from config import (
    OPENAI_API_KEY,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    SEPARATORS,
    SIMILARITY_SEARCH_K
)


def create_vector_store(text):
    """
    Create a FAISS vector store from text.

    Args:
        text (str): Input text to be chunked and embedded

    Returns:
        FAISS: Vector store containing document embeddings
    """
    text_splitter = RecursiveCharacterTextSplitter(
        separators=SEPARATORS,
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        length_function=len
    )
    chunks = text_splitter.split_text(text)

    embeddings = OpenAIEmbeddings(api_key=OPENAI_API_KEY)
    vector_store = FAISS.from_texts(chunks, embeddings)

    return vector_store


def search_similar_documents(vector_store, query, k=SIMILARITY_SEARCH_K):
    """
    Search for similar documents in the vector store.

    Args:
        vector_store (FAISS): Vector store to search
        query (str): Search query
        k (int): Number of results to return

    Returns:
        list: List of similar documents
    """
    return vector_store.similarity_search(query, k=k)
