@echo off
REM PDF Chatbot Runner Script for Windows

echo 🚀 Starting PDF Chatbot...
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo ⚠️  Virtual environment not found. Creating one...
    python -m venv venv
    echo ✅ Virtual environment created!
)

REM Activate virtual environment
echo 📦 Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if .env exists
if not exist ".env" (
    echo ⚠️  .env file not found. Please create one from .env.example
    echo    copy .env.example .env
    echo    Then add your OpenAI API key to .env
    pause
    exit /b 1
)

REM Install requirements
echo 📚 Installing dependencies...
pip install -q -r requirements.txt

REM Run the application
echo ✨ Launching Streamlit app...
echo.
streamlit run src/app.py
