# 📚 PDF Chatbot

A Streamlit-based intelligent chatbot that allows you to upload PDF documents and ask questions about their content. The application uses OpenAI's GPT models and LangChain to provide accurate answers based on the uploaded documents.

## ✨ Features

- 📄 Upload and process PDF documents
- 🔍 Intelligent text extraction and chunking
- 🧠 Vector-based semantic search using FAISS
- 💬 Natural language question answering
- 🎯 Shows relevant document sections used for answers
- 🚀 Clean, professional, and modular code structure

## 🏗️ Project Structure

```
PythonProject/
│
├── src/
│   ├── __init__.py
│   └── app.py                 # Main Streamlit application
│
├── utils/
│   ├── __init__.py
│   ├── pdf_processor.py       # PDF text extraction utilities
│   ├── vector_store.py        # Vector store and embeddings
│   └── qa_chain.py            # Question-answering chain
│
├── config.py                  # Configuration settings
├── requirements.txt           # Python dependencies
├── .env.example              # Environment variables template
├── .gitignore                # Git ignore rules
└── README.md                 # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd PythonProject
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```
   Then edit `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

### Running the Application

```bash
streamlit run src/app.py
```

The application will open in your default web browser at `http://localhost:8501`

## 📖 Usage

1. **Upload a PDF**: Click on "Browse files" in the sidebar and select a PDF document
2. **Wait for Processing**: The app will extract text and create embeddings
3. **Ask Questions**: Type your question in the text input box
4. **Get Answers**: The chatbot will provide answers based on the document content
5. **View Sources**: Expand "View relevant document sections" to see the source text used for the answer

## ⚙️ Configuration

All configuration settings can be modified in `config.py`:

- **Model Settings**: Change GPT model, temperature, embedding model
- **Text Chunking**: Adjust chunk size and overlap
- **Search Parameters**: Modify similarity search results count
- **UI Elements**: Customize page title and instructions

## 🛠️ Technologies Used

- **Streamlit**: Web application framework
- **LangChain**: LLM orchestration framework
- **OpenAI**: GPT models and embeddings
- **FAISS**: Vector similarity search
- **PyPDF2**: PDF text extraction
- **Python-dotenv**: Environment variable management

## 📝 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername]

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Powered by [OpenAI](https://openai.com/)
- Uses [LangChain](https://python.langchain.com/)

## 📧 Support

If you have any questions or need help, please open an issue or reach out!

---

⭐ If you found this project helpful, please give it a star!
