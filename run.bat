
@echo off
cd /d "%~dp0"

call venv\Scripts\activate

echo Starting RAG Chatbot...
streamlit run app.py

pause
