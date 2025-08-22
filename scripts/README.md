# Amazon Chatbot FAQ Generator Scripts

This directory contains scripts to generate sample FAQ data for your Amazon chatbot application.

## Scripts Overview

### 1. `generate_sample_faqs.py` (Interactive Version)
- **Purpose**: Generates comprehensive sample FAQ data for Amazon chatbot
- **Features**: 
  - Interactive prompts for user confirmation
  - Option to keep or clear existing FAQs
  - Detailed progress reporting
- **Use Case**: When you want control over the FAQ generation process

### 2. `generate_sample_faqs_simple.py` (Automated Version) ⭐ **Recommended**
- **Purpose**: Automatically generates sample FAQ data without user prompts
- **Features**:
  - Automatically clears existing FAQs
  - Creates new sample FAQs
  - Colorful console output with emojis
  - No user interaction required
- **Use Case**: For automated deployment or when you want to quickly populate the database

## What's Included

The scripts generate **40 comprehensive FAQs** covering these Amazon customer service areas:

- **Order Management** (4 FAQs)
  - Order tracking, cancellation, address changes, order status
- **Returns & Refunds** (4 FAQs)
  - Return process, refund timing, packaging requirements, damaged items
- **Prime Membership** (4 FAQs)
  - Benefits, pricing, family sharing, cancellation
- **Payment & Billing** (4 FAQs)
  - Payment methods, adding cards, payment issues, split payments
- **Shipping & Delivery** (4 FAQs)
  - Shipping times, delivery options, scheduling, missed deliveries
- **Product Information** (4 FAQs)
  - Authenticity, marketplace sellers, reviews, product questions
- **Account & Security** (4 FAQs)
  - Password changes, security, 2FA, multiple accounts
- **Gift Cards & Promotions** (4 FAQs)
  - Gift card usage, promo codes, Lightning Deals, balance checking
- **Customer Service** (4 FAQs)
  - Contact methods, service hours, problem reporting, A-to-Z Guarantee

## Prerequisites

Before running the scripts, ensure you have:

1. **MongoDB running** and accessible
2. **Environment variables set** (MongoDB connection string, etc.)
3. **Dependencies installed** (FastAPI, motor, etc.)
4. **Embedding service configured** (for vector search functionality)

## Usage

### Quick Start (Recommended)

```bash
# Navigate to the scripts directory
cd scripts

# Run the simple version (automated)
python generate_sample_faqs_simple.py
```

### Interactive Version

```bash
# Run the interactive version
python generate_sample_faqs.py
```

## Expected Output

The script will:

1. ✅ Connect to MongoDB
2. 📋 Check for existing FAQs
3. 🗑️ Clear existing FAQs (if any)
4. 🚀 Generate 40 new sample FAQs
5. 📝 Create embeddings for each FAQ
6. 🎉 Confirm successful creation
7. 📊 Display total FAQ count
8. 🔌 Close database connection

## Sample FAQ Examples

Here are a few examples of what gets generated:

**Order Tracking:**
- **Q**: "How do I track my Amazon order?"
- **A**: "You can track your Amazon order by going to 'Your Orders' in your account..."

**Prime Benefits:**
- **Q**: "What is Amazon Prime and what are the benefits?"
- **A**: "Amazon Prime is a membership program that offers unlimited free two-day shipping..."

**Returns:**
- **Q**: "How do I return an item to Amazon?"
- **A**: "To return an item, go to 'Your Orders', find the order containing the item..."

## Troubleshooting

### Common Issues

1. **Import Errors**: Make sure you're running from the project root or scripts directory
2. **Database Connection**: Verify MongoDB is running and connection string is correct
3. **Embedding Service**: Ensure your embedding service is properly configured
4. **Permissions**: Check that you have write access to the database

### Error Messages

- `❌ Error creating FAQ`: Usually indicates an issue with the embedding service
- `Database not connected`: Check your MongoDB connection
- `Module not found`: Verify your Python path and dependencies
- `Database objects do not implement truth value testing`: Fixed in latest version

### Step-by-Step Troubleshooting

If you encounter the "Database objects do not implement truth value testing" error:

1. **First, check your environment:**
   ```bash
   cd scripts
   python check_environment.py
   ```

2. **Test database connection:**
   ```bash
   python test_db_connection.py
   ```

3. **If both pass, run the FAQ generator:**
   ```bash
   python generate_sample_faqs_simple.py
   ```

### Environment Setup

Make sure you have a `.env` file in your project root with:

```env
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/
DATABASE_NAME=faq_chatbot
COLLECTION_NAME=faqs
OPENAI_API_KEY=your_openai_api_key_here
```

## Customization

To add your own FAQs or modify existing ones:

1. Edit the `SAMPLE_FAQS` list in the script
2. Add new FAQ objects with `question` and `answer` fields
3. Run the script to populate the database

## Database Schema

Each FAQ document contains:
- `question`: The FAQ question text
- `answer`: The detailed answer text
- `embedding`: Vector representation for similarity search
- `created_at`: Timestamp when FAQ was created
- `updated_at`: Timestamp when FAQ was last updated
- `_id`: Unique MongoDB ObjectId

## Next Steps

After running the script:

1. **Test your chatbot** with the new FAQ data
2. **Verify vector search** is working correctly
3. **Add more FAQs** as needed for your specific use case
4. **Monitor performance** and adjust as necessary

## Support

If you encounter issues:

1. Check the console output for error messages
2. Verify your environment configuration
3. Ensure all dependencies are installed
4. Check MongoDB connection and permissions

---

**Happy FAQ Generation! 🚀**
