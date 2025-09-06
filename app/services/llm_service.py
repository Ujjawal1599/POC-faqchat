import os
import openai
import google.generativeai as genai
from typing import List
from dotenv import load_dotenv
from ..models import FAQ

load_dotenv()

class LLMService:
    def __init__(self):
        # Try Gemini first, fallback to OpenAI if needed
        self.provider = os.getenv("LLM_PROVIDER", "gemini").lower()
        
        if self.provider == "gemini":
            try:
                api_key = os.getenv("GEMINI_API_KEY")
                if not api_key:
                    print("⚠️  GEMINI_API_KEY not found for LLM, falling back to OpenAI")
                    self.provider = "openai"
                else:
                    genai.configure(api_key=api_key)
                    self.model = genai.GenerativeModel(os.getenv("LLM_MODEL", "gemini-1.5-flash"))
                    print("✅ Using Gemini for LLM responses")
                    return
            except Exception as e:
                print(f"⚠️  Gemini LLM setup failed: {e}, falling back to OpenAI")
                self.provider = "openai"
        
        # OpenAI fallback
        if self.provider == "openai":
            try:
                api_key = os.getenv("OPENAI_API_KEY")
                if not api_key:
                    raise ValueError("OPENAI_API_KEY not found")
                
                self.client = openai.OpenAI(api_key=api_key)
                self.model = os.getenv("LLM_MODEL", "gpt-3.5-turbo")
                print("✅ Using OpenAI for LLM responses")
            except Exception as e:
                print(f"❌ OpenAI LLM setup failed: {e}")
                raise e
    
    async def generate_response(self, user_query: str, relevant_faqs: List[FAQ]) -> str:
        """Generate conversational response using retrieved FAQs as context."""
        try:
            # Prepare context from relevant FAQs
            context = self._prepare_context(relevant_faqs)
            print("Context:---------->", context)
            
            # Create system prompt
            system_prompt = f"""You are a helpful FAQ chatbot. Use the following FAQ information to answer the user's question in a conversational and helpful manner. If the FAQs don't contain relevant information, politely say so.

FAQ Context:
{context}

Instructions:
- Be conversational and friendly
- Use the FAQ information to provide accurate answers
- If multiple FAQs are relevant, combine the information naturally
- Keep responses concise but informative
- If no relevant FAQ exists, politely inform the user"""
            
            # Generate response based on provider
            if self.provider == "gemini":
                # Gemini response generation
                prompt = f"{system_prompt}\n\nUser Question: {user_query}"
                response = self.model.generate_content(prompt)
                print("response",response)
                return response.text
            else:
                # OpenAI response generation
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_query}
                    ],
                    max_tokens=500,
                    temperature=0.7
                )
                return response.choices[0].message.content
            
        except Exception as e:
            print(f"Error generating LLM response: {e}")
            return "I apologize, but I'm having trouble processing your request right now. Please try again later."
    
    def _prepare_context(self, faqs: List[FAQ]) -> str:
        """Prepare context string from FAQ list."""
        if not faqs:
            return "No relevant FAQs found."
        
        context_parts = []
        for i, faq in enumerate(faqs, 1):
            context_parts.append(f"FAQ {i}:")
            context_parts.append(f"Question: {faq.question}")
            context_parts.append(f"Answer: {faq.answer}")
            context_parts.append("")
        
        return "\n".join(context_parts)

# Global instance
llm_service = LLMService()
