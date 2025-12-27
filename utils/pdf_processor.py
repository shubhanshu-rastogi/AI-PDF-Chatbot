"""
PDF processing utilities for text extraction.
"""

import streamlit as st
from PyPDF2 import PdfReader


def extract_text_from_pdf(uploaded_file):
    """
    Extract text from an uploaded PDF file.

    Args:
        uploaded_file: Streamlit UploadedFile object

    Returns:
        str: Extracted text from all pages
    """
    reader = PdfReader(uploaded_file)
    text_parts = []

    for i, page in enumerate(reader.pages):
        page_text = page.extract_text()
        if page_text:
            text_parts.append(page_text)
        else:
            st.warning(f"No extractable text found on page {i+1}")

    return "\n".join(text_parts)
