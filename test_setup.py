#!/usr/bin/env python3
"""
Test script to verify the FAQ Chatbot setup.
Run this to check if your MongoDB connection and basic services are working.
"""

import asyncio
import os
import sys
from dotenv import load_dotenv

# Add the app directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

def test_imports():
    """Test if all required modules can be imported."""
    print("🔍 Testing imports...")
    
    try:
        from database import db
        print("✅ Database module imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import database module: {e}")
        return False
    
    try:
        from services.embedding_service import embedding_service
        print("✅ Embedding service imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import embedding service: {e}")
        return False
    
    try:
        from services.llm_service import llm_service
        print("✅ LLM service imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import LLM service: {e}")
        return False
    
    try:
        from services.faq_service import faq_service
        print("✅ FAQ service imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import FAQ service: {e}")
        return False
    
    return True

async def test_database_connection():
    """Test MongoDB Atlas connection."""
    print("\n🔍 Testing database connection...")
    
    try:
        from database import db
        await db.connect_db()
        print("✅ Successfully connected to MongoDB Atlas")
        
        # Test collection access
        collection = db.get_collection("faqs")
        print("✅ Successfully accessed 'faqs' collection")
        
        # Get collection stats
        stats = await collection.estimated_document_count()
        print(f"✅ Collection contains approximately {stats} documents")
        
        await db.close_db()
        print("✅ Database connection closed successfully")
        return True
        
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False

async def test_embedding_service():
    """Test OpenAI embedding service."""
    print("\n🔍 Testing embedding service...")
    
    try:
        from services.embedding_service import embedding_service
        
        # Test embedding generation
        test_text = "Hello, this is a test message."
        embedding = await embedding_service.generate_embedding(test_text)
        
        if embedding and len(embedding) == 1536:
            print("✅ Embedding service working correctly")
            print(f"   Generated embedding with {len(embedding)} dimensions")
            return True
        else:
            print("❌ Embedding service returned invalid data")
            return False
            
    except Exception as e:
        print(f"❌ Embedding service test failed: {e}")
        return False

async def test_faq_service():
    """Test FAQ service basic operations."""
    print("\n🔍 Testing FAQ service...")
    
    try:
        from services.faq_service import faq_service
        
        # Test getting all FAQs
        faqs = await faq_service.get_all_faqs()
        print(f"✅ FAQ service working - found {len(faqs)} FAQs")
        
        if faqs:
            print("   Sample FAQ:")
            sample_faq = faqs[0]
            print(f"   Q: {sample_faq.question[:50]}...")
            print(f"   A: {sample_faq.answer[:50]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ FAQ service test failed: {e}")
        return False

async def main():
    """Run all tests."""
    print("🚀 FAQ Chatbot Setup Test")
    print("=" * 40)
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("❌ .env file not found!")
        print("Please create a .env file with your configuration.")
        print("You can copy env.example to .env and fill in your values.")
        return False
    
    # Load environment variables
    load_dotenv()
    
    # Check required environment variables
    required_vars = ['MONGODB_URI', 'OPENAI_API_KEY']
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    
    if missing_vars:
        print(f"❌ Missing required environment variables: {', '.join(missing_vars)}")
        print("Please check your .env file.")
        return False
    
    print("✅ Environment variables loaded")
    
    # Run tests
    tests = [
        ("Import Test", test_imports),
        ("Database Connection", test_database_connection),
        ("Embedding Service", test_embedding_service),
        ("FAQ Service", test_faq_service),
    ]
    
    results = []
    for test_name, test_func in tests:
        if asyncio.iscoroutinefunction(test_func):
            result = await test_func()
        else:
            result = test_func()
        results.append((test_name, result))
    
    # Print summary
    print("\n" + "=" * 40)
    print("📊 Test Results Summary")
    print("=" * 40)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Your setup is working correctly.")
        print("You can now:")
        print("1. Start the backend: python start.py")
        print("2. Start the frontend: cd frontend && npm start")
        print("3. Access the API docs: http://localhost:8000/docs")
    else:
        print("\n⚠️  Some tests failed. Please check the errors above.")
        print("Make sure your MongoDB Atlas connection and OpenAI API key are correct.")
    
    return passed == total

if __name__ == "__main__":
    success = asyncio.run(main())
    sys.exit(0 if success else 1)
