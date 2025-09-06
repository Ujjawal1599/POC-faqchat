#!/usr/bin/env python3
"""
MongoDB Atlas Vector Search Index Setup Script
This script will help you create the proper vector search index
"""

import asyncio
import sys
import os

# Add the parent directory to the path so we can import app modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import db

async def setup_vector_index():
    """Provide instructions for setting up vector search index."""
    try:
        # Connect to database
        await db.connect_db()
        print("✅ Connected to database successfully!")
        
        # Get database info
        db_name = db.database.name
        collection_name = os.getenv("COLLECTION_NAME", "faqs")
        
        print(f"📊 Database: {db_name}")
        print(f"📁 Collection: {collection_name}")
        
        # Check if vector search index exists
        try:
            # Try to run a simple aggregation to see if index exists
            pipeline = [
                {
                    "$vectorSearch": {
                        "queryVector": [0.1] * 768,  # Dummy vector
                        "path": "embedding",
                        "numCandidates": 10,
                        "limit": 5,
                        "index": "default"
                    }
                }
            ]
            
            cursor = db.database[collection_name].aggregate(pipeline)
            await cursor.to_list(length=1)  # Try to execute
            print("✅ Vector search index 'default' exists and is working!")
            
        except Exception as e:
            print(f"❌ Vector search index 'default' is not working: {e}")
            print("\n🔧 SETUP INSTRUCTIONS:")
            print("=" * 50)
            print("1. Go to MongoDB Atlas dashboard")
            print("2. Navigate to your cluster")
            print("3. Click 'Search' tab")
            print("4. Click 'Create Search Index'")
            print("5. Choose 'JSON Editor'")
            print("6. Use this configuration:")
            print()
            print("""{
  "mappings": {
    "dynamic": true,
    "fields": {
      "embedding": {
        "dimensions": 768,
        "similarity": "cosine",
        "type": "knnVector"
      }
    }
  }
}""")
            print()
            print("7. Set Index Name: 'default'")
            print("8. Click 'Create Index'")
            print("9. Wait for index to build (may take a few minutes)")
            print("\n💡 After creating the index, restart your application!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        raise e
    finally:
        # Close database connection
        await db.close_db()
        print("🔌 Database connection closed")

if __name__ == "__main__":
    print("🔧 MongoDB Atlas Vector Search Index Setup")
    print("=" * 50)
    asyncio.run(setup_vector_index())
    print("✨ Setup check completed!")


