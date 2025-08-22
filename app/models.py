from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from bson import ObjectId

class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v, info):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return ObjectId(v)

    @classmethod
    def __get_pydantic_json_schema__(cls, field_schema, field):
        field_schema.update(type="string")

class FAQBase(BaseModel):
    question: str = Field(..., description="FAQ question")
    answer: str = Field(..., description="FAQ answer")
    
class FAQCreate(FAQBase):
    pass

class FAQ(FAQBase):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    embedding: Optional[List[float]] = Field(None, description="Vector embedding")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class ChatRequest(BaseModel):
    message: str = Field(..., description="User's chat message")
    
class ChatResponse(BaseModel):
    response: str = Field(..., description="Bot's response")
    relevant_faqs: Optional[List[FAQ]] = Field(None, description="Relevant FAQs used")
    confidence: Optional[float] = Field(None, description="Confidence score")
    
class FAQResponse(BaseModel):
    success: bool
    message: str
    data: Optional[FAQ] = None