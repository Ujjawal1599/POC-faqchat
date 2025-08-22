#!/usr/bin/env python3
"""
Sample data script to populate the FAQ database with initial data.
Run this after setting up your MongoDB Atlas connection and vector search index.
"""

import asyncio
import os
import sys
from dotenv import load_dotenv

# Add the app directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from app.database import db
from app.services.embedding_service import embedding_service
from app.services.faq_service import faq_service

# Sample FAQ data
SAMPLE_FAQS = [
    {
        "question": "What is MongoDB Atlas?",
        "answer": "MongoDB Atlas is a fully-managed cloud database service that offers automated deployment, scaling, monitoring, and backup solutions for MongoDB databases. It provides a secure, scalable, and reliable platform for your applications."
    },
    {
        "question": "How does vector search work in MongoDB?",
        "answer": "Vector search in MongoDB uses machine learning models to convert text into numerical vectors (embeddings) and then finds similar content by comparing these vectors. It enables semantic search, meaning you can find relevant results even when the exact words don't match."
    },
    {
        "question": "What is RAG (Retrieval-Augmented Generation)?",
        "answer": "RAG is an AI technique that combines information retrieval with text generation. It first retrieves relevant documents or knowledge from a database, then uses that context to generate more accurate and informed responses. This approach improves the quality and reliability of AI-generated content."
    },
    {
        "question": "How do I create a vector search index in MongoDB Atlas?",
        "answer": "To create a vector search index in MongoDB Atlas: 1) Go to your cluster in Atlas, 2) Navigate to Search tab, 3) Click 'Create Search Index', 4) Choose 'JSON Editor', 5) Define the index with 'knnVector' type, specify the embedding field, dimensions, and metric (usually cosine)."
    },
    {
        "question": "What are the benefits of using FastAPI?",
        "answer": "FastAPI offers several benefits: automatic API documentation generation, built-in data validation with Pydantic, high performance comparable to Node.js and Go, automatic type checking, support for async/await, and easy integration with modern Python features."
    },
    {
        "question": "How do embeddings improve search accuracy?",
        "answer": "Embeddings improve search accuracy by capturing semantic meaning rather than just literal text matching. They can understand context, synonyms, and related concepts, allowing users to find relevant information even when they use different words or phrasing than what's in the database."
    },
    {
        "question": "What is the difference between semantic search and keyword search?",
        "answer": "Keyword search looks for exact word matches, while semantic search understands meaning and context. Semantic search can find relevant results even when the exact keywords aren't present, making it more intelligent and user-friendly for finding information."
    },
    {
        "question": "How do I optimize vector search performance?",
        "answer": "To optimize vector search performance: use appropriate index dimensions, choose the right distance metric (cosine, euclidean, or dot product), limit the number of candidates and results, and ensure your embeddings are properly normalized. Also consider using approximate nearest neighbor algorithms for large datasets."
    }
]

async def populate_sample_data():
    """Populate the database with sample FAQ data."""
    try:
        # Connect to database
        await db.connect_db()
        print("✅ Connected to MongoDB Atlas")
        
        # Check if FAQs already exist
        existing_faqs = await faq_service.get_all_faqs()
        if existing_faqs:
            print(f"⚠️  Database already contains {len(existing_faqs)} FAQs")
            response = input("Do you want to add sample data anyway? (y/N): ")
            if response.lower() != 'y':
                print("Operation cancelled.")
                return
        
        print(f"📝 Adding {len(SAMPLE_FAQS)} sample FAQs...")
        
        # Add sample FAQs
        for i, faq_data in enumerate(SAMPLE_FAQS, 1):
            try:
                faq = await faq_service.create_faq(faq_data)
                print(f"✅ Added FAQ {i}: {faq_data['question'][:50]}...")
            except Exception as e:
                print(f"❌ Failed to add FAQ {i}: {e}")
        
        # Verify the data
        final_count = await faq_service.get_all_faqs()
        print(f"\n🎉 Successfully populated database with {len(final_count)} FAQs!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        await db.close_db()
        print("👋 Disconnected from MongoDB")

if __name__ == "__main__":
    print("🚀 FAQ Sample Data Populator")
    print("=" * 40)
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("❌ .env file not found!")
        print("Please create a .env file with your MongoDB Atlas connection string and OpenAI API key.")
        sys.exit(1)
    
    # Load environment variables
    load_dotenv()
    
    # Check required environment variables
    required_vars = ['MONGODB_URI', 'OPENAI_API_KEY']
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    
    if missing_vars:
        print(f"❌ Missing required environment variables: {', '.join(missing_vars)}")
        print("Please check your .env file.")
        sys.exit(1)
    
    # Run the population script
    asyncio.run(populate_sample_data())
