from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import db
from .api import chat, faqs

# Create FastAPI app
app = FastAPI(
    title="FAQ Chatbot API",
    description="RAG-based FAQ chatbot using MongoDB Atlas Vector Search",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(chat.router, prefix="/api/v1", tags=["chat"])
app.include_router(faqs.router, prefix="/api/v1", tags=["faqs"])

@app.on_event("startup")
async def startup_event():
    """Connect to MongoDB on startup."""
    await db.connect_db()
    print("🚀 FAQ Chatbot API started successfully!")

@app.on_event("shutdown")
async def shutdown_event():
    """Close MongoDB connection on shutdown."""
    await db.close_db()
    print("👋 FAQ Chatbot API shutdown complete!")

@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Welcome to FAQ Chatbot API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "FAQ Chatbot API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
