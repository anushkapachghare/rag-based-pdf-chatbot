# 📚 RAG-Based PDF Chatbot

A Python-based Retrieval-Augmented Generation (RAG) chatbot that allows users to upload PDF documents and ask questions based on their content.

## 🚀 Project Overview

This project uses RAG architecture to retrieve relevant information from uploaded PDF documents and generate answers using the Google Gemini API.

Instead of answering from general knowledge, the chatbot uses relevant document content as context.

## ✨ Features

- Upload PDF documents
- Extract text from PDF files
- Split text into smaller chunks
- Generate text embeddings
- Store embeddings in ChromaDB
- Retrieve relevant document chunks
- Generate answers using Google Gemini API
- Display sources used for answers

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- Sentence Transformers
- ChromaDB
- PyPDF
- Python-dotenv

## ⚙️ Project Architecture

PDF Upload → Text Extraction → Text Chunking → Embeddings → ChromaDB → Relevant Context Retrieval → Gemini API → Answer

## 📁 Project Structure

```text
rag-chatbot/
│
├── app.py
├── rag.py
├── ingest.py
├── install.bat
├── run.bat
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
```

## 💻 Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd rag-chatbot
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project folder:

```text
GEMINI_API_KEY=your_api_key_here
```

5. Run the application:

```bash
streamlit run app.py
```

## 📸 Screenshots

<img width="933" height="868" alt="image" src="https://github.com/user-attachments/assets/a5618f8a-f3ee-4e77-b6dd-51fd8f11faab" />


## 🔮 Future Improvements

- Support multiple PDF documents
- Improve document management
- Add chat history
- Improve error handling
- Optimize document indexing

## 👩‍💻 Author

Anushka Pachghare

GitHub: Add your GitHub profile link here
