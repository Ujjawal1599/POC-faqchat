#!/usr/bin/env python3
"""
Script to generate sample FAQ data for Amazon chatbot
This script creates realistic FAQ entries covering common Amazon customer service scenarios
"""

import asyncio
import sys
import os
from datetime import datetime
from typing import List, Dict, Any

# Add the app directory to the path so we can import our models and services
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from app.database import db
from app.models import FAQCreate
from app.services.faq_service import faq_service

# Sample FAQ data for Amazon chatbot
SAMPLE_FAQS = [
    # Order Management
    {
        "question": "How do I track my Amazon order?",
        "answer": "You can track your Amazon order by going to 'Your Orders' in your account, clicking on the specific order, and viewing the tracking information. You'll also receive email updates with tracking details and can use the Amazon mobile app for real-time updates."
    },
    {
        "question": "Can I cancel my order after it's placed?",
        "answer": "Yes, you can cancel most orders within 30 minutes of placing them. Go to 'Your Orders', find the order you want to cancel, and click 'Cancel items'. If the order has already shipped, you may need to return it instead. Some items like digital content, gift cards, and certain marketplace items cannot be cancelled."
    },
    {
        "question": "How do I change my delivery address for an order?",
        "answer": "To change your delivery address, go to 'Your Orders', find the order, and click 'Change delivery address' if available. Note that you can only change the address if the order hasn't shipped yet. If it has shipped, you may need to contact customer service or wait for delivery and then return the item."
    },
    {
        "question": "What does 'Order Confirmed' mean?",
        "answer": "'Order Confirmed' means Amazon has received your order and is processing it. This is the first step after placing an order. The next statuses are typically 'Preparing for Shipment', 'Shipped', and 'Delivered'. You'll receive email updates as your order progresses through these stages."
    },
    
    # Returns and Refunds
    {
        "question": "How do I return an item to Amazon?",
        "answer": "To return an item, go to 'Your Orders', find the order containing the item, click 'Return or replace items', select the item you want to return, choose a reason, and select your preferred return method. You can return items by mail, drop-off at Amazon locations, or schedule a pickup. Most items can be returned within 30 days of delivery."
    },
    {
        "question": "How long does it take to get a refund?",
        "answer": "Refund processing times vary: 1-2 business days for Amazon gift cards, 3-5 business days for debit/credit cards, 5-7 business days for checking accounts, and up to 10 business days for international cards. The refund appears on your statement within 1-2 billing cycles depending on your bank."
    },
    {
        "question": "Can I return items without the original packaging?",
        "answer": "While it's best to return items in their original packaging, you can return most items without it. However, some items like electronics or collectibles may require original packaging for a full refund. Check the specific item's return policy in your order details."
    },
    {
        "question": "What if my item arrives damaged?",
        "answer": "If your item arrives damaged, take photos of the damage and contact Amazon customer service immediately. You can report the issue through 'Your Orders' by selecting 'Get help with this order' and choosing 'Item arrived damaged'. Amazon will typically provide a replacement or full refund."
    },
    
    # Prime Membership
    {
        "question": "What is Amazon Prime and what are the benefits?",
        "answer": "Amazon Prime is a membership program that offers unlimited free two-day shipping on millions of items, access to Prime Video streaming, Prime Music, Prime Gaming, unlimited photo storage, and exclusive deals. Additional benefits include Prime Day sales, early access to Lightning Deals, and free same-day delivery in select areas."
    },
    {
        "question": "How much does Amazon Prime cost?",
        "answer": "Amazon Prime costs $14.99 per month or $139 per year. Students can get Prime Student for $7.49 per month or $69 per year. EBT and Medicaid recipients can get Prime Access for $6.99 per month. You can also try Prime free for 30 days before subscribing."
    },
    {
        "question": "Can I share my Prime benefits with family?",
        "answer": "Yes, you can share your Prime benefits with up to 4 family members through Amazon Household. Each member gets their own account with access to Prime shipping, Prime Video, Prime Music, and other benefits. You can add adults, teens, and children to your household."
    },
    {
        "question": "How do I cancel my Prime membership?",
        "answer": "To cancel Prime, go to 'Your Account' > 'Prime Membership' > 'Manage Membership' > 'End Membership'. You can choose to cancel immediately or at the end of your current billing period. If you cancel mid-month, you'll still have access to Prime benefits until the end of that billing period."
    },
    
    # Payment and Billing
    {
        "question": "What payment methods does Amazon accept?",
        "answer": "Amazon accepts major credit cards (Visa, MasterCard, American Express, Discover), debit cards, Amazon Store Card, Amazon Secured Card, gift cards, and checking accounts. You can also use Amazon Pay, which allows you to pay with your Amazon account on other websites."
    },
    {
        "question": "How do I add a new payment method?",
        "answer": "To add a payment method, go to 'Your Account' > 'Payment options' > 'Add a payment method'. You can add credit/debit cards, checking accounts, or Amazon gift cards. You can also set a default payment method and manage multiple payment options."
    },
    {
        "question": "Why was my payment declined?",
        "answer": "Payment declines can happen due to insufficient funds, expired cards, incorrect billing address, fraud protection, or card restrictions. Check that your card is valid, has sufficient funds, and the billing address matches your card statement. Contact your bank if the issue persists."
    },
    {
        "question": "Can I split payment between multiple methods?",
        "answer": "Yes, you can split payment between multiple methods. During checkout, you can use a gift card balance first, then pay the remaining amount with another payment method. You can also use multiple gift cards for a single purchase."
    },
    
    # Shipping and Delivery
    {
        "question": "How long does Amazon shipping take?",
        "answer": "Shipping times vary: Prime members get free 2-day shipping on eligible items, with same-day delivery available in select areas. Standard shipping takes 5-8 business days, and economy shipping takes 6-10 business days. International shipping can take 1-3 weeks depending on the destination."
    },
    {
        "question": "What are Amazon's delivery options?",
        "answer": "Amazon offers various delivery options including standard delivery, expedited shipping, same-day delivery (Prime members), Amazon Day delivery (choose a specific day), Amazon Hub lockers, and Amazon Key for in-home delivery. You can also choose delivery instructions and preferences in your account."
    },
    {
        "question": "Can I schedule a specific delivery time?",
        "answer": "Yes, you can schedule delivery for a specific day using Amazon Day delivery (Prime members) or choose from available delivery windows during checkout. Some areas also offer same-day delivery with time slots. You can also set delivery preferences in your account for future orders."
    },
    {
        "question": "What if I'm not home when my package arrives?",
        "answer": "If you're not home, Amazon will attempt delivery and may leave the package in a secure location, with a neighbor, or at a nearby Amazon Hub locker. You can also authorize delivery to a garage or porch using Amazon Key, or choose to have packages delivered to your workplace."
    },
    
    # Product Information
    {
        "question": "How do I know if a product is authentic?",
        "answer": "Amazon sells authentic products directly and through authorized sellers. Look for 'Ships from and sold by Amazon.com' for direct sales, or check seller ratings and reviews. Amazon's A-to-Z Guarantee protects you from counterfeit items. If you receive a fake product, report it immediately."
    },
    {
        "question": "What's the difference between Amazon and Marketplace sellers?",
        "answer": "Amazon sells products directly and handles shipping, returns, and customer service. Marketplace sellers are third-party businesses that sell through Amazon's platform. They handle their own shipping and customer service, but Amazon's A-to-Z Guarantee still protects your purchase. Check seller ratings and reviews before buying from marketplace sellers."
    },
    {
        "question": "How do I read product reviews?",
        "answer": "Product reviews are displayed below the product description. You can filter reviews by rating, date, verified purchases, and helpfulness. Look for detailed reviews with photos and check the overall rating. Be aware that some reviews may be incentivized or fake - focus on verified purchase reviews."
    },
    {
        "question": "Can I ask questions about a product before buying?",
        "answer": "Yes, you can ask questions about products on their detail pages. Look for the 'Ask a question' section below the product description. Other customers and sometimes the seller or manufacturer will answer your questions. You can also contact the seller directly for marketplace items."
    },
    
    # Account and Security
    {
        "question": "How do I change my Amazon password?",
        "answer": "To change your password, go to 'Your Account' > 'Login & security' > 'Password' > 'Edit'. You'll need to enter your current password and then create a new one. Make sure your new password is strong and unique. You can also enable two-factor authentication for additional security."
    },
    {
        "question": "What should I do if my account is hacked?",
        "answer": "If you suspect your account is compromised, immediately change your password, enable two-factor authentication, check your order history for unauthorized purchases, and review your payment methods. Contact Amazon customer service immediately if you see suspicious activity. You can also report security issues through your account settings."
    },
    {
        "question": "How do I enable two-factor authentication?",
        "answer": "To enable two-factor authentication, go to 'Your Account' > 'Login & security' > 'Two-Step Verification (2SV) settings' > 'Edit'. You can choose between SMS text messages, authenticator apps, or security keys. This adds an extra layer of security to your account."
    },
    {
        "question": "Can I have multiple Amazon accounts?",
        "answer": "Yes, you can have multiple Amazon accounts with different email addresses. This is useful for separating personal and business purchases, or for family members who want their own accounts. Each account will have its own order history, Prime membership, and payment methods."
    },
    
    # Gift Cards and Promotions
    {
        "question": "How do Amazon gift cards work?",
        "answer": "Amazon gift cards can be purchased online or at retail stores and redeemed on Amazon.com. They never expire and can be used for any purchase. You can apply multiple gift cards to a single order, and any unused balance remains on the card for future use. Gift cards are a great way to give someone the freedom to choose their own gift."
    },
    {
        "question": "How do I use a promotional code?",
        "answer": "To use a promotional code, enter it in the 'Gift cards & promotional codes' field during checkout, before clicking 'Place your order'. The discount will be applied to your order total. Make sure the code is valid and hasn't expired. Some codes have restrictions on eligible items or minimum purchase amounts."
    },
    {
        "question": "What are Lightning Deals?",
        "answer": "Lightning Deals are limited-time offers on Amazon with significant discounts. They have a limited quantity and time limit, often selling out quickly. Prime members get early access to Lightning Deals. You can find them on the 'Today's Deals' page or through the Amazon mobile app. Act fast as these deals are truly limited-time offers."
    },
    {
        "question": "How do I check my gift card balance?",
        "answer": "To check your gift card balance, go to 'Your Account' > 'Gift cards' > 'View balance and activity'. You can also check the balance by going to 'Your Account' > 'Payment options' > 'Amazon.com Gift Cards'. The balance will be automatically applied to your next purchase."
    },
    
    # Customer Service
    {
        "question": "How do I contact Amazon customer service?",
        "answer": "You can contact Amazon customer service through multiple channels: online chat, phone (1-888-280-4331), email, or social media. The fastest way is usually through the 'Help' section in your account or the Amazon mobile app. You can also get help with specific orders by going to 'Your Orders' and selecting 'Get help with this order'."
    },
    {
        "question": "What are Amazon's customer service hours?",
        "answer": "Amazon customer service is available 24/7 through online chat and email. Phone support is available 24/7 as well. You can get help anytime, day or night. For urgent issues with orders, the online chat and phone support are typically the fastest options."
    },
    {
        "question": "How do I report a problem with an order?",
        "answer": "To report a problem with an order, go to 'Your Orders', find the specific order, and click 'Get help with this order'. Choose the type of problem (damaged item, wrong item, late delivery, etc.) and follow the prompts. You can also contact customer service directly for complex issues."
    },
    {
        "question": "What is Amazon's A-to-Z Guarantee?",
        "answer": "Amazon's A-to-Z Guarantee protects you when buying items from third-party sellers on Amazon. It covers items that arrive late, are damaged, or don't match the description. If you can't resolve an issue with the seller, Amazon will step in and may provide a refund or replacement. This guarantee applies to most marketplace purchases."
    }
]

async def generate_sample_faqs():
    """Generate and insert sample FAQ data into MongoDB."""
    try:
        # Connect to database
        await db.connect_db()
        print("Connected to MongoDB successfully!")
        
        # Check if FAQs already exist
        existing_faqs = await faq_service.get_all_faqs()
        if existing_faqs:
            print(f"Found {len(existing_faqs)} existing FAQs in database.")
            response = input("Do you want to clear existing FAQs and add new ones? (y/N): ")
            if response.lower() == 'y':
                # Clear existing FAQs
                for faq in existing_faqs:
                    await faq_service.delete_faq(str(faq.id))
                print("Cleared existing FAQs.")
            else:
                print("Keeping existing FAQs. Exiting.")
                return
        
        print(f"Generating {len(SAMPLE_FAQS)} sample FAQs...")
        
        # Insert sample FAQs
        created_faqs = []
        for i, faq_data in enumerate(SAMPLE_FAQS, 1):
            try:
                faq_create = FAQCreate(**faq_data)
                created_faq = await faq_service.create_faq(faq_create)
                created_faqs.append(created_faq)
                print(f"Created FAQ {i}/{len(SAMPLE_FAQS)}: {faq_data['question'][:50]}...")
                
                # Small delay to avoid overwhelming the embedding service
                await asyncio.sleep(0.1)
                
            except Exception as e:
                print(f"Error creating FAQ {i}: {e}")
                continue
        
        print(f"\n✅ Successfully created {len(created_faqs)} sample FAQs!")
        print("\nSample FAQs created include:")
        print("- Order management and tracking")
        print("- Returns and refunds")
        print("- Prime membership benefits")
        print("- Payment and billing")
        print("- Shipping and delivery")
        print("- Product information")
        print("- Account security")
        print("- Gift cards and promotions")
        print("- Customer service")
        
        # Verify the FAQs were created
        all_faqs = await faq_service.get_all_faqs()
        print(f"\nTotal FAQs in database: {len(all_faqs)}")
        
    except Exception as e:
        print(f"Error: {e}")
        raise
    finally:
        # Close database connection
        if db.database is not None:
            db.database.client.close()
            print("Database connection closed.")

async def main():
    """Main function to run the FAQ generation script."""
    print("🚀 Amazon Chatbot FAQ Generator")
    print("=" * 50)
    
    try:
        await generate_sample_faqs()
        print("\n🎉 FAQ generation completed successfully!")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Script interrupted by user.")
    except Exception as e:
        print(f"\n❌ Error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    # Run the async main function
    asyncio.run(main())
