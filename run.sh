#!/bin/bash

# PDF Chatbot Runner Script

echo "🚀 Starting PDF Chatbot..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "⚠️  Virtual environment not found. Creating one..."
    python3 -m venv venv
    echo "✅ Virtual environment created!"
fi

# Activate virtual environment
echo "📦 Activating virtual environment..."
source venv/bin/activate

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found. Please create one from .env.example"
    echo "   cp .env.example .env"
    echo "   Then add your OpenAI API key to .env"
    exit 1
fi

# Install requirements if needed
echo "📚 Checking dependencies..."
pip install -q -r requirements.txt

# Run the application
echo "✨ Launching Streamlit app..."
echo ""
streamlit run src/app.py
