#!/usr/bin/env python3
"""
Database status checker for FAQ Chatbot
This script will check the database connection, count FAQs, and verify vector search setup
"""

import asyncio
import sys
import os

# Add the parent directory to the path so we can import app modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import db
from app.services.faq_service import faq_service

async def check_database_status():
    """Check database status and FAQ count."""
    try:
        # Connect to database
        await db.connect_db()
        print("✅ Connected to database successfully!")
        
        # Get the FAQs collection
        collection = db.get_collection("faqs")
        
        # Count total documents
        total_count = await collection.count_documents({})
        print(f"📊 Total FAQs in database: {total_count}")
        
        if total_count == 0:
            print("⚠️  No FAQs found in database!")
            print("💡 You need to run the FAQ generation script first:")
            print("   python scripts/generate_sample_faqs_simple.py")
            return
        
        # Get a sample FAQ to check structure
        sample_faq = await collection.find_one({})
        if sample_faq:
            print(f"📝 Sample FAQ structure:")
            print(f"   Question: {sample_faq.get('question', 'N/A')[:50]}...")
            print(f"   Has embedding: {'Yes' if 'embedding' in sample_faq else 'No'}")
            if 'embedding' in sample_faq:
                embedding_length = len(sample_faq['embedding'])
                print(f"   Embedding dimension: {embedding_length}")
        
        # Check if vector search index exists
        try:
            # Try to run a simple vector search query
            test_query = "amazon order"
            print(f"\n🔍 Testing vector search with query: '{test_query}'")
            
            relevant_faqs = await faq_service.search_similar_faqs(test_query, limit=3)
            print(f"✅ Vector search returned {len(relevant_faqs)} results")
            
            if relevant_faqs:
                print("📋 Top result:")
                print(f"   Question: {relevant_faqs[0].question[:80]}...")
                print(f"   Answer: {relevant_faqs[0].answer[:100]}...")
            else:
                print("⚠️  No results found from vector search")
                
        except Exception as e:
            print(f"❌ Vector search failed: {e}")
            print("💡 This suggests the vector search index is not properly configured")
            print("📚 Check MongoDB Atlas Vector Search setup")
        
    except Exception as e:
        print(f"❌ Error checking database: {e}")
        raise e
    finally:
        # Close database connection
        await db.close_db()
        print("🔌 Database connection closed")

if __name__ == "__main__":
    print("🔍 Checking database status...")
    asyncio.run(check_database_status())
    print("✨ Database status check completed!")


