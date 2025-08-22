import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
from urllib.parse import quote_plus, urlparse, urlunparse

load_dotenv()

class Database:
    client: AsyncIOMotorClient = None
    database = None
    
    @classmethod
    async def connect_db(cls):
        """Create database connection."""
        try:
            mongodb_uri = os.getenv("MONGODB_URI")
            print("MONGODB_URI:", mongodb_uri)
            
            # Parse and escape the URI if it contains special characters
            if mongodb_uri and '@' in mongodb_uri:
                # Parse the URI
                parsed = urlparse(mongodb_uri)
                
                # Escape username and password if they exist
                if parsed.username:
                    escaped_username = quote_plus(parsed.username)
                else:
                    escaped_username = parsed.username
                    
                if parsed.password:
                    escaped_password = quote_plus(parsed.password)
                else:
                    escaped_password = parsed.password
                
                # Reconstruct the URI with escaped credentials
                netloc = parsed.netloc
                if escaped_username and escaped_password:
                    netloc = f"{escaped_username}:{escaped_password}@{parsed.hostname}"
                    if parsed.port:
                        netloc += f":{parsed.port}"
                elif escaped_username:
                    netloc = f"{escaped_username}@{parsed.hostname}"
                    if parsed.port:
                        netloc += f":{parsed.port}"
                
                # Create new parsed URI
                new_parsed = parsed._replace(netloc=netloc)
                mongodb_uri = urlunparse(new_parsed)
            
            cls.client = AsyncIOMotorClient(mongodb_uri)
            cls.database = cls.client[os.getenv("DATABASE_NAME", "faq_chatbot")]
            print("Connected to MongoDB Atlas!")
        except Exception as e:
            print(f"Error connecting to MongoDB: {e}")
            raise e
    
    @classmethod
    async def close_db(cls):
        """Close database connection."""
        if cls.client:
            cls.client.close()
            print("Disconnected from MongoDB!")
    
    @classmethod
    def get_collection(cls, collection_name: str):
        """Get collection from database."""
        return cls.database[collection_name]

# Database instance
db = Database()
