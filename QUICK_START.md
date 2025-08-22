# 🚀 Quick Start Guide

Get your RAG-based FAQ chatbot running in minutes!

## ⚡ Quick Setup

### 1. Environment Setup
```bash
# Copy environment template
cp env.example .env

# Edit .env with your credentials
# - MONGODB_URI: Your MongoDB Atlas connection string
# - OPENAI_API_KEY: Your OpenAI API key
```

### 2. Install Dependencies
```bash
# Backend dependencies
pip install -r requirements.txt

# Frontend dependencies
cd frontend
npm install
cd ..
```

### 3. MongoDB Atlas Vector Search Index
Create this index in your `faqs` collection:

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

### 4. Test Your Setup
```bash
# Run the test script
python test_setup.py
```

### 5. Start the Application
```bash
# Terminal 1: Start backend
python start.py

# Terminal 2: Start frontend
cd frontend
npm start
```

### 6. Access Your Chatbot
- **Frontend**: http://localhost:3000
- **API Docs**: http://localhost:8000/docs
- **Backend**: http://localhost:8000

## 🧪 Test with Sample Data

```bash
# Populate with sample FAQs
python scripts/sample_data.py
```

## 🔍 What You Get

✅ **RAG Pipeline**: Retrieval + Generation using MongoDB Vector Search  
✅ **Vector Search**: Semantic similarity search with OpenAI embeddings  
✅ **FastAPI Backend**: High-performance async API with automatic docs  
✅ **React Frontend**: Modern chatbot interface with FAQ management  
✅ **MongoDB Atlas**: Cloud database with vector search capabilities  

## 🚨 Troubleshooting

- **Connection Error**: Check your MongoDB Atlas connection string
- **API Key Error**: Verify your OpenAI API key is valid
- **Vector Search Error**: Ensure the index is created correctly
- **Port Conflicts**: Change ports in `.env` if needed

## 📚 Next Steps

1. Add your own FAQ data through the web interface
2. Customize the LLM prompts in `app/services/llm_service.py`
3. Adjust vector search parameters in `app/services/faq_service.py`
4. Deploy to production (update CORS settings)

## 🆘 Need Help?

- Check the full README.md for detailed instructions
- Run `python test_setup.py` to diagnose issues
- Review the API documentation at `/docs`
- Check the console logs for error messages

---

**Happy Chatbot Building! 🤖✨**
