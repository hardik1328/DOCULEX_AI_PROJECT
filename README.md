# Doculex AI - Contract Intelligence API

Doculex AI is a powerful Multi-Modal Retrieval-Augmented Generation (RAG) system designed to analyze contracts and extract intelligence using Google's Gemini LLM. It allows users to ingest documents, extract structured fields, and perform interactive Q&A over contract data.

## 🚀 Features

- **Multi-Modal Ingestion**: Support for parsing PDFs and extracting text, tables, and images.
- **Contract Extraction**: Automatically extract key structured fields from complex legal documents.
- **Contract Q&A (RAG)**: Chat with your contracts to find specific clauses, risks, or obligations.
- **Vector Search**: Utilizes ChromaDB for efficient retrieval-augmented generation.
- **Audit Logging**: Tracks extraction and query history for compliance.
- **Admin Interface**: Manage users, documents, and system health.

## 🛠️ Tech Stack

- **Backend**: [FastAPI](https://fastapi.tiangolo.com/)
- **LLM**: [Google Gemini AI](https://ai.google.dev/)
- **Vector DB**: [ChromaDB](https://www.trychroma.com/)
- **ORM**: [SQLAlchemy](https://www.sqlalchemy.org/)
- **Parsing**: [PyPDF](https://pypdf.readthedocs.io/en/stable/)
- **Containerization**: [Docker](https://www.docker.com/)

## ⚙️ Setup & Installation

### Prerequisites

- Python 3.11+
- Docker & Docker Compose (optional)
- Gemini API Key

### Configuration

1. Clone the repository and navigate to the project directory.
2. Create a `.env` file based on `.env.example`:
   ```bash
   cp .env.example .env
   ```
3. Open `.env` and add your `GEMINI_API_KEY`:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

## 🏃 Running the Application

### Option 1: Using Docker (Recommended)

The easiest way to run the application is using Docker Compose:

```bash
docker-compose up --build
```
The API will be available at `http://localhost:8000`.

### Option 2: Local Python Environment

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python app/main.py
   ```

## 📖 API Documentation

Once the server is running, you can access the interactive API documentation at:

- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## 📂 Project Structure

```text
├── app/
│   ├── core/           # Configuration and core logic
│   ├── models/         # SQLAlchemy models
│   ├── routers/        # API route handlers
│   ├── services/       # Business logic (Gemini, Chroma, etc.)
│   └── main.py         # Application entry point
├── data/               # Persistent data (SQLite, Chroma, Uploads)
├── Dockerfile          # Docker build instructions
├── docker-compose.yml  # Docker Compose orchestration
└── requirements.txt    # Python dependencies
```


