# RAG-Based FAQ Chatbot

A Retrieval-Augmented Generation (RAG) chatbot that uses MongoDB Atlas Vector Search to provide intelligent FAQ responses.

## Features

- **Vector Search**: Semantic search using MongoDB Atlas Vector Search
- **RAG Pipeline**: Retrieval + Generation using OpenAI embeddings and LLM
- **FastAPI Backend**: High-performance Python API
- **React Frontend**: Modern chatbot interface
- **MongoDB Atlas**: Cloud database with vector search capabilities

## Architecture

```
User Query → Embedding Generation → Vector Search → Context Retrieval → LLM Generation → Response
```

## Setup Instructions

### 1. Environment Setup

1. Copy `env.example` to `.env`:
   ```bash
   cp env.example .env
   ```

2. Edit `.env` and fill in your configuration:
   - `MONGODB_URI`: Your MongoDB Atlas connection string
   - `OPENAI_API_KEY`: Your OpenAI API key
   - Other settings can be left as default

### 2. MongoDB Atlas Setup

1. **Create Vector Search Index:**
   - Go to your MongoDB Atlas cluster
   - Navigate to the "Search" tab
   - Click "Create Search Index"
   - Choose "JSON Editor" and paste this configuration:

```json
{
  "mappings": {
    "dynamic": true,
    "fields": {
      "embedding": {
        "dimensions": 1536,
        "similarity": "cosine",
        "type": "knnVector"
      }
    }
  }
}
```

2. **Index Configuration:**
   - Field: `embedding`
   - Type: `knnVector`
   - Dimensions: `1536` (for OpenAI embeddings)
   - Metric: `cosine`

### 3. Backend Setup

```bash
# Install Python dependencies
pip install -r requirements.txt

# Run the FastAPI server
python start.py
```

**Alternative ways to run:**
```bash
# Using uvicorn directly
uvicorn app.main:app --reload

# Using the module
python -m uvicorn app.main:app --reload
```

### 4. Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install Node.js dependencies
npm install

# Start the React development server
npm start
```

### 5. Populate Sample Data (Optional)

```bash
# Run the sample data script to populate with initial FAQs
python scripts/sample_data.py
```

### 6. Access the Application

- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Frontend**: http://localhost:3000

## API Endpoints

- `POST /chat` - Chat with the FAQ bot
- `POST /faqs` - Add new FAQ entries
- `GET /faqs` - List all FAQs
- `DELETE /faqs/{id}` - Delete FAQ entry

## Project Structure

```
├── app/                    # FastAPI backend
│   ├── main.py           # Main application
│   ├── models.py         # Pydantic models
│   ├── database.py       # MongoDB connection
│   ├── services/         # Business logic
│   └── api/              # API routes
├── frontend/              # React frontend
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Usage

1. Start the backend server
2. Start the React frontend
3. Open the chatbot interface
4. Ask questions and get intelligent responses based on your FAQ database
