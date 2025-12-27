"""
PDF Chatbot Application
A Streamlit-based chatbot that answers questions from uploaded PDF documents.
"""

import streamlit as st
from utils.pdf_processor import extract_text_from_pdf
from utils.vector_store import create_vector_store, search_similar_documents
from utils.qa_chain import generate_answer
from config import PAGE_TITLE, SIDEBAR_TITLE, UPLOAD_INSTRUCTIONS


def main():
    """Main application function."""
    st.set_page_config(page_title=PAGE_TITLE, page_icon="📚", layout="wide")
    st.header(PAGE_TITLE)

    with st.sidebar:
        st.title(SIDEBAR_TITLE)
        uploaded_file = st.file_uploader(
            UPLOAD_INSTRUCTIONS,
            type=["pdf"]
        )

    if uploaded_file is not None:
        process_pdf_and_chat(uploaded_file)


def process_pdf_and_chat(uploaded_file):
    """Process uploaded PDF and enable Q&A."""

    with st.spinner("Extracting text from PDF..."):
        text = extract_text_from_pdf(uploaded_file)

    if not text.strip():
        st.error("No text could be extracted from this PDF.")
        return

    with st.spinner("Creating embeddings and vector store..."):
        vector_store = create_vector_store(text)

    st.success("PDF processed successfully! Ask your questions below.")

    user_question = st.text_input("Ask a question about the document:")

    if user_question:
        with st.spinner("Generating answer..."):
            relevant_docs = search_similar_documents(vector_store, user_question)
            answer = generate_answer(relevant_docs, user_question)

            st.write("### Answer:")
            st.write(answer)

            with st.expander("View relevant document sections"):
                for i, doc in enumerate(relevant_docs, 1):
                    st.write(f"**Section {i}:**")
                    st.write(doc.page_content)
                    st.write("---")


if __name__ == "__main__":
    main()
