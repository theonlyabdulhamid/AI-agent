# AI Research Assistant

An AI-powered document research application that allows users to upload PDF documents and ask questions about their contents. It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded documents and generate context-aware answers using a Large Language Model (LLM).

## Features

- **PDF Upload:** Upload PDF documents for processing.
- **Text Extraction:** Extract text from PDF files using PyMuPDF.
- **Text Chunking:** Divide extracted text into smaller chunks for efficient retrieval.
- **Semantic Embeddings:** Convert text into numerical vector representations using Sentence Transformers.
- **Vector Storage:** Store and retrieve document embeddings using ChromaDB.
- **AI Question Answering:** Ask questions about uploaded documents using the Groq API.
- **Context-Aware Responses:** Generate answers based on relevant document content through RAG.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | Backend API framework |
| React | Frontend development |
| PyMuPDF | PDF text extraction |
| Sentence Transformers | Text embeddings |
| ChromaDB | Vector database |
| Groq API | LLM-powered response generation |
| Pydantic | Data validation |

## How It Works

The application follows a Retrieval-Augmented Generation (RAG) workflow.

1. **Upload:** The user uploads a PDF document.
2. **Extraction:** PyMuPDF extracts the text from the document.
3. **Chunking:** The extracted text is divided into smaller overlapping chunks.
4. **Embedding:** Sentence Transformers converts the chunks into vector embeddings.
5. **Storage:** ChromaDB stores the embeddings and their associated text.
6. **Retrieval:** When a user asks a question, relevant document chunks are retrieved through semantic search.
7. **Generation:** The retrieved context is sent to the Groq API to generate an answer.

## Project Structure

```text
AI-agent/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes.py
│   │   │
│   │   ├── core/
│   │   │   └── config.py
│   │   │
│   │   ├── database/
│   │   │   └── chroma.py
│   │   │
│   │   ├── schemas/
│   │   │   └── document.py
│   │   │
│   │   └── services/
│   │       ├── chunking.py
│   │       ├── document_processor.py
│   │       ├── embeddings.py
│   │       ├── groq_service.py
│   │       ├── rag.py
│   │       └── retrieval.py
│   │
│   ├── main.py
│   ├── requirements.txt
│   └── .env
│
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/theonlyabdulhamid/AI-agent.git
```

```bash
cd AI-agent
```

### 2. Navigate to the backend

```bash
cd backend
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Linux/macOS**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file inside the backend directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your Groq API key. Never commit your API key to GitHub.

### 6. Run the application

```bash
uvicorn main:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

### 7. Explore the API

FastAPI provides interactive API documentation at:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/health` | Check API health |
| POST | `/upload` | Upload and process PDF documents |
| POST | `/ask` | Ask questions about uploaded documents |

## AI Model

The project uses the Groq API to access the `openai/gpt-oss-120b` model for AI-powered response generation.

## What I Am Learning and Building

This project is part of my journey into AI Engineering. Through its development, I am gaining practical experience with:

- Building REST APIs using FastAPI.
- Working with Large Language Models and LLM APIs.
- Understanding Retrieval-Augmented Generation (RAG).
- Text processing and embedding generation.
- Vector databases and semantic search.
- Integrating AI services into backend applications.

## Future Improvements

- Complete the React frontend and integrate it with the backend.
- Add document source references to generated answers.
- Improve retrieval accuracy.
- Implement document management and deletion.
- Add automated testing.
- Deploy the application.

## Author

**Abdulhamid Umar**

- GitHub: [@theonlyabdulhamid](https://github.com/theonlyabdulhamid)
- LinkedIn: [Abdulhamid Umar](https://linkedin.com/in/abdulhamid-umar-979ab8375/)