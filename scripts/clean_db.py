#!/usr/bin/env python3
"""
Database cleanup script for FAQ Chatbot
This script will clear all FAQs and embeddings from the database
"""

import asyncio
import sys
import os

# Add the parent directory to the path so we can import app modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import db

async def clean_database():
    """Clear all FAQs and embeddings from the database."""
    try:
        # Connect to database
        await db.connect_db()
        print("✅ Connected to database")
        
        # Get the FAQs collection
        collection = db.get_collection("faqs")
        
        # Count existing documents
        count = await collection.count_documents({})
        print(f"📊 Found {count} existing FAQs in database")
        
        if count == 0:
            print("ℹ️  Database is already empty")
            return
        
        # Clear all documents
        result = await collection.delete_many({})
        print(f"🗑️  Deleted {result.deleted_count} FAQs from database")
        
        # Verify deletion
        new_count = await collection.count_documents({})
        print(f"✅ Database cleaned. Remaining FAQs: {new_count}")
        
    except Exception as e:
        print(f"❌ Error cleaning database: {e}")
        raise e
    finally:
        # Close database connection
        await db.close_db()
        print("🔌 Database connection closed")

if __name__ == "__main__":
    print("🧹 Starting database cleanup...")
    asyncio.run(clean_database())
    print("✨ Database cleanup completed!")
