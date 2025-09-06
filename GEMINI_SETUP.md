# 🚀 Gemini Integration Setup Guide

This guide will help you set up Google's Gemini AI for your FAQ chatbot instead of OpenAI.

## 🎯 **Why Switch to Gemini?**

- ✅ **No quota issues** - More generous free tier
- ✅ **Cost-effective** - Often cheaper than OpenAI
- ✅ **Good performance** - Comparable embedding quality
- ✅ **Easy setup** - Simple API integration

## 🔑 **Step 1: Get Gemini API Key**

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key (starts with `AIza...`)

## 📝 **Step 2: Update Environment Variables**

1. Copy `env.example` to `.env`:
   ```bash
   cp env.example .env
   ```

2. Edit `.env` and add your Gemini API key:
   ```bash
   # AI Provider Configuration
   EMBEDDING_PROVIDER=gemini
   
   # Gemini Configuration
   GEMINI_API_KEY=AIzaSyC...your_actual_key_here
   
   # Keep OpenAI as fallback (optional)
   OPENAI_API_KEY=your_openai_key_here
   ```

## 📦 **Step 3: Install Dependencies**

```bash
pip install google-generativeai
```

Or update all requirements:
```bash
pip install -r requirements.txt
```

## 🧪 **Step 4: Test Gemini Integration**

```bash
cd scripts
python test_gemini_integration.py
```

You should see:
```
🧪 Testing Gemini Integration
========================================
📝 Test text: How do I track my Amazon order?
🚀 Generating embedding...
✅ Embedding generated successfully!
📊 Embedding dimensions: 768
🔢 First 5 values: [0.123, -0.456, 0.789, ...]
```

## 🚀 **Step 5: Generate FAQs with Embeddings**

Now you can run the regular FAQ generator with Gemini:

```bash
cd scripts
python generate_sample_faqs_simple.py
```

## 🔄 **Fallback Behavior**

The system automatically falls back to OpenAI if:
- `GEMINI_API_KEY` is not set
- Gemini API fails
- You set `EMBEDDING_PROVIDER=openai`

## 🆚 **Provider Comparison**

| Feature | Gemini | OpenAI |
|---------|--------|--------|
| Free Tier | 15 requests/minute | 3 requests/minute |
| Cost | $0.0001/1K chars | $0.0001/1K tokens |
| Setup | Simple | Simple |
| Fallback | ✅ Yes | ❌ No |

## 🚨 **Troubleshooting**

### **"Module not found" error**
```bash
pip install google-generativeai
```

### **"API key not found" error**
- Check your `.env` file has `GEMINI_API_KEY=your_key`
- Restart your terminal/IDE after updating `.env`

### **"Quota exceeded" error**
- Check your [Google AI Studio usage](https://makersuite.google.com/app/apikey)
- Wait for quota reset or upgrade plan

## 🎉 **You're All Set!**

Your FAQ chatbot now uses Gemini for embeddings and will work without OpenAI API quota issues!


