from typing import List, Optional
from bson import ObjectId
from ..database import db
from ..models import FAQ, FAQCreate
from .embedding_service import embedding_service
import os

class FAQService:
    def __init__(self):
        self._collection_name = os.getenv("COLLECTION_NAME", "faqs")
    
    @property
    def collection(self):
        """Get collection with lazy initialization."""
        if db.database is None:
            raise RuntimeError("Database not connected. Call db.connect_db() first.")
        return db.database[self._collection_name]
    
    async def create_faq(self, faq_data: FAQCreate) -> FAQ:
        """Create a new FAQ with embedding."""
        try:
            # Generate embedding for the question
            question_embedding = await embedding_service.generate_embedding(faq_data.question)
            print("question_embedding",question_embedding)
            
            # Create FAQ document
            faq_doc = {
                "question": faq_data.question,
                "answer": faq_data.answer,
                "embedding": question_embedding
            }
            
            result = await self.collection.insert_one(faq_doc)
            faq_doc["_id"] = result.inserted_id
            
            return FAQ(**faq_doc)
            
        except Exception as e:
            print(f"Error creating FAQ: {e}")
            raise e
    
    async def get_all_faqs(self) -> List[FAQ]:
        """Get all FAQs from the collection."""
        try:
            cursor = self.collection.find({})
            faqs = []
            async for document in cursor:
                faqs.append(FAQ(**document))
            return faqs
        except Exception as e:
            print(f"Error fetching FAQs: {e}")
            raise e
    
    async def search_similar_faqs(self, query: str, limit: int = 5) -> List[FAQ]:
        """Search for similar FAQs using vector search."""
        try:
            # Generate embedding for the query
            query_embedding = await embedding_service.generate_embedding(query)
            print("query_embedding",query_embedding)
            
            # Perform vector search using MongoDB Atlas Vector Search
            pipeline = [
                {
                    "$vectorSearch": {
                        "queryVector": query_embedding,
                        "path": "embedding",
                        "numCandidates": limit * 2,
                        "limit": limit,
                        "index": os.getenv("VECTOR_SEARCH_INDEX_NAME", "default")
                    }
                },
                {
                    "$project": {
                        "question": 1,
                        "answer": 1,
                        "embedding": 1,
                        "created_at": 1,
                        "updated_at": 1,
                        "score": {"$meta": "vectorSearchScore"}
                    }
                }
            ]
            
            cursor = self.collection.aggregate(pipeline)
            faqs = []
            print("cursor",cursor)
            async for document in cursor:
                faq = FAQ(**document)
                faqs.append(faq)
            print('faqs',faqs)
            return faqs
            
        except Exception as e:
            print(f"Error in vector search: {e}")
            # Fallback to text search if vector search fails
            return await self._fallback_text_search(query, limit)
    
    async def _fallback_text_search(self, query: str, limit: int) -> List[FAQ]:
        """Fallback text search if vector search fails."""
        try:
            # Simple text search using regex
            cursor = self.collection.find({
                "$or": [
                    {"question": {"$regex": query, "$options": "i"}},
                    {"answer": {"$regex": query, "$options": "i"}}
                ]
            }).limit(limit)
            
            faqs = []
            async for document in cursor:
                faqs.append(FAQ(**document))
            return faqs
            
        except Exception as e:
            print(f"Error in fallback search: {e}")
            return []
    
    async def delete_faq(self, faq_id: str) -> bool:
        """Delete a FAQ entry."""
        try:
            result = await self.collection.delete_one({"_id": ObjectId(faq_id)})
            return result.deleted_count > 0
        except Exception as e:
            print(f"Error deleting FAQ: {e}")
            raise e
    
    async def get_faq_by_id(self, faq_id: str) -> Optional[FAQ]:
        """Get a FAQ by ID."""
        try:
            document = await self.collection.find_one({"_id": ObjectId(faq_id)})
            if document:
                return FAQ(**document)
            return None
        except Exception as e:
            print(f"Error fetching FAQ by ID: {e}")
            raise e
    
    async def update_faq(self, faq_id: str, faq_data: FAQCreate) -> Optional[FAQ]:
        """Update a FAQ and regenerate its embedding."""
        try:
            # Generate new embedding for the updated question
            question_embedding = await embedding_service.generate_embedding(faq_data.question)
            
            # Update document
            result = await self.collection.update_one(
                {"_id": ObjectId(faq_id)},
                {
                    "$set": {
                        "question": faq_data.question,
                        "answer": faq_data.answer,
                        "embedding": question_embedding,
                        "updated_at": FAQ.updated_at.default_factory()
                    }
                }
            )
            
            if result.modified_count > 0:
                # Return updated FAQ
                updated_doc = await self.collection.find_one({"_id": ObjectId(faq_id)})
                return FAQ(**updated_doc)
            
            return None
            
        except Exception as e:
            print(f"Error updating FAQ: {e}")
            raise e

# Global instance
faq_service = FAQService()