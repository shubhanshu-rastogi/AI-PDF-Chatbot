"""
Configuration file for PDF Chatbot application.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# OpenAI API Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Model Configuration
EMBEDDING_MODEL = "text-embedding-ada-002"
CHAT_MODEL = "gpt-3.5-turbo"
TEMPERATURE = 0

# Text Splitting Configuration
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
SEPARATORS = ["\n\n", "\n", " ", ""]

# Vector Store Configuration
SIMILARITY_SEARCH_K = 3

# UI Configuration
PAGE_TITLE = "📚 PDF Chatbot"
SIDEBAR_TITLE = "Your Documents"
UPLOAD_INSTRUCTIONS = "Upload a PDF file and start asking questions"

# Chain Configuration
CHAIN_TYPE = "stuff"
