import os
import google.generativeai as genai
from typing import List
from dotenv import load_dotenv

load_dotenv()

class EmbeddingService:
    def __init__(self):
        # Try Gemini first, fallback to OpenAI if needed
        self.provider = os.getenv("EMBEDDING_PROVIDER", "gemini").lower()
        
        if self.provider == "gemini":
            try:
                api_key = os.getenv("GEMINI_API_KEY")
                if not api_key:
                    print("⚠️  GEMINI_API_KEY not found, falling back to OpenAI")
                    self.provider = "openai"
                else:
                    genai.configure(api_key=api_key)
                    # Store API key for direct embedding calls
                    self.gemini_api_key = api_key
                    print("✅ Using Gemini for embeddings")
                    return
            except Exception as e:
                print(f"⚠️  Gemini setup failed: {e}, falling back to OpenAI")
                self.provider = "openai"
        
        # OpenAI fallback
        if self.provider == "openai":
            try:
                import openai
                api_key = os.getenv("OPENAI_API_KEY")
                if not api_key:
                    raise ValueError("OPENAI_API_KEY not found")
                
                self.client = openai.OpenAI(api_key=api_key)
                self.model = os.getenv("EMBEDDING_MODEL", "text-embedding-ada-002")
                print("✅ Using OpenAI for embeddings")
            except Exception as e:
                print(f"❌ OpenAI setup failed: {e}")
                raise e
    
    async def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding for given text using Gemini or OpenAI."""
        try:
            if self.provider == "gemini":
                # Gemini embedding - use the correct API
                import requests
                url = "https://generativelanguage.googleapis.com/v1beta/models/embedding-001:embedContent"
                headers = {
                    "Content-Type": "application/json",
                }
                data = {
                    "model": "models/embedding-001",
                    "content": {
                        "parts": [{"text": text}]
                    }
                }
                
                response = requests.post(
                    f"{url}?key={self.gemini_api_key}",
                    headers=headers,
                    json=data
                )
                response.raise_for_status()
                
                result = response.json()
                return result["embedding"]["values"]
            else:
                # OpenAI embedding
                response = self.client.embeddings.create(
                    model=self.model,
                    input=text
                )
                return response.data[0].embedding
        except Exception as e:
            print(f"Error generating embedding with {self.provider}: {e}")
            raise e
    
    async def generate_embeddings_batch(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple texts."""
        try:
            if self.provider == "gemini":
                # Gemini batch embedding - process one by one
                embeddings = []
                for text in texts:
                    embedding = await self.generate_embedding(text)
                    embeddings.append(embedding)
                return embeddings
            else:
                # OpenAI batch embedding
                response = self.client.embeddings.create(
                    model=self.model,
                    input=texts
                )
                return [data.embedding for data in response.data]
        except Exception as e:
            print(f"Error generating batch embeddings with {self.provider}: {e}")
            raise e

# Global instance
embedding_service = EmbeddingService()
