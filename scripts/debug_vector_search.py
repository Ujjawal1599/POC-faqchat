#!/usr/bin/env python3
"""
Debug Vector Search Issues
This script will examine the database data and vector search configuration in detail
"""

import asyncio
import sys
import os
import json

# Add the parent directory to the path so we can import app modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import db

async def debug_vector_search():
    """Debug vector search issues by examining data and configuration."""
    try:
        # Connect to database
        await db.connect_db()
        print("✅ Connected to database successfully!")
        
        collection = db.get_collection("faqs")
        
        # Check total documents
        total_count = await collection.count_documents({})
        print(f"📊 Total FAQs in database: {total_count}")
        
        if total_count == 0:
            print("❌ No FAQs found in database!")
            return
        
        # Examine a few documents in detail
        print("\n🔍 Examining document structure...")
        sample_docs = await collection.find({}).limit(3).to_list(length=3)
        
        for i, doc in enumerate(sample_docs):
            print(f"\n📄 Document {i+1}:")
            print(f"   ID: {doc.get('_id')}")
            print(f"   Question: {doc.get('question', 'N/A')[:60]}...")
            print(f"   Has embedding: {'Yes' if 'embedding' in doc else 'No'}")
            
            if 'embedding' in doc:
                embedding = doc['embedding']
                print(f"   Embedding type: {type(embedding)}")
                print(f"   Embedding length: {len(embedding)}")
                print(f"   First 5 values: {embedding[:5]}")
                print(f"   Last 5 values: {embedding[-5:]}")
                
                # Check if embedding is a list of floats
                if isinstance(embedding, list):
                    float_count = sum(1 for x in embedding if isinstance(x, (int, float)))
                    print(f"   Float values: {float_count}/{len(embedding)}")
        
        # Test vector search with actual data
        print("\n🧪 Testing vector search with actual data...")
        
        # Get a real embedding from the database
        sample_doc = await collection.find_one({})
        if sample_doc and 'embedding' in sample_doc:
            real_embedding = sample_doc['embedding']
            print(f"   Using real embedding from: {sample_doc.get('question', 'N/A')[:50]}...")
            
            # Test vector search with this real embedding
            pipeline = [
                {
                    "$vectorSearch": {
                        "queryVector": real_embedding,
                        "path": "embedding",
                        "numCandidates": 10,
                        "limit": 5,
                        "index": "default"
                    }
                },
                {
                    "$project": {
                        "question": 1,
                        "answer": 1,
                        "score": {"$meta": "vectorSearchScore"}
                    }
                }
            ]
            
            try:
                cursor = collection.aggregate(pipeline)
                results = await cursor.to_list(length=10)
                print(f"   ✅ Vector search returned {len(results)} results")
                
                for j, result in enumerate(results[:3]):
                    print(f"   Result {j+1}: {result.get('question', 'N/A')[:50]}... (Score: {result.get('score', 'N/A')})")
                    
            except Exception as e:
                print(f"   ❌ Vector search failed: {e}")
                
                # Try to get more details about the error
                if "index" in str(e).lower():
                    print("   💡 This suggests an index configuration issue")
                elif "vector" in str(e).lower():
                    print("   💡 This suggests a vector data type issue")
        
        # Check index configuration
        print("\n📋 Checking index configuration...")
        try:
            # List all indexes
            indexes = await collection.list_indexes().to_list(length=10)
            print(f"   Found {len(indexes)} indexes:")
            
            for idx in indexes:
                print(f"   - {idx.get('name', 'unnamed')}: {idx.get('type', 'unknown')}")
                if 'mappings' in idx:
                    print(f"     Mappings: {json.dumps(idx['mappings'], indent=2)}")
                    
        except Exception as e:
            print(f"   ❌ Error listing indexes: {e}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        raise e
    finally:
        # Close database connection
        await db.close_db()
        print("🔌 Database connection closed")

if __name__ == "__main__":
    print("🐛 Debug Vector Search Issues")
    print("=" * 50)
    asyncio.run(debug_vector_search())
    print("✨ Debug completed!")


