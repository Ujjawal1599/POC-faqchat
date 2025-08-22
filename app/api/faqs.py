from fastapi import APIRouter, HTTPException
from typing import List
from ..models import FAQ, FAQCreate, FAQResponse
from ..services.faq_service import faq_service

router = APIRouter()

@router.post("/faqs", response_model=FAQResponse)
async def create_faq(faq_data: FAQCreate):
    """Create a new FAQ entry."""
    try:
        faq = await faq_service.create_faq(faq_data)
        return FAQResponse(
            success=True,
            message="FAQ created successfully",
            data=faq
        )
    except Exception as e:
        print(f"Error creating FAQ: {e}")
        raise HTTPException(
            status_code=500,
            detail="Failed to create FAQ"
        )

@router.get("/faqs", response_model=List[FAQ])
async def get_all_faqs():
    """Get all FAQ entries."""
    try:
        return await faq_service.get_all_faqs()
    except Exception as e:
        print(f"Error fetching FAQs: {e}")
        raise HTTPException(
            status_code=500,
            detail="Failed to fetch FAQs"
        )

@router.get("/faqs/{faq_id}", response_model=FAQ)
async def get_faq(faq_id: str):
    """Get a specific FAQ by ID."""
    try:
        faq = await faq_service.get_faq_by_id(faq_id)
        if not faq:
            raise HTTPException(status_code=404, detail="FAQ not found")
        return faq
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error fetching FAQ: {e}")
        raise HTTPException(
            status_code=500,
            detail="Failed to fetch FAQ"
        )

@router.put("/faqs/{faq_id}", response_model=FAQResponse)
async def update_faq(faq_id: str, faq_data: FAQCreate):
    """Update an existing FAQ entry."""
    try:
        updated_faq = await faq_service.update_faq(faq_id, faq_data)
        if not updated_faq:
            raise HTTPException(status_code=404, detail="FAQ not found")
        
        return FAQResponse(
            success=True,
            message="FAQ updated successfully",
            data=updated_faq
        )
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error updating FAQ: {e}")
        raise HTTPException(
            status_code=500,
            detail="Failed to update FAQ"
        )

@router.delete("/faqs/{faq_id}")
async def delete_faq(faq_id: str):
    """Delete a FAQ entry."""
    try:
        deleted = await faq_service.delete_faq(faq_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="FAQ not found")
        
        return {"message": "FAQ deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error deleting FAQ: {e}")
        raise HTTPException(
            status_code=500,
            detail="Failed to delete FAQ"
        )
