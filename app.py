import os
import asyncio
from dotenv import load_dotenv
from google import genai
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

# 1. Load the secrets
load_dotenv()
TG_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GEMINI_KEY = os.getenv("GEMINI_API_KEY")

# 2. Setup Gemini
client = genai.Client(api_key=GEMINI_KEY)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    
    # Send to Gemini
    response = client.models.generate_content(
        model="gemini-2.0-flash", 
        contents=user_text
    )
    
    await update.message.reply_text(response.text)

if __name__ == "__main__":
    if not TG_TOKEN or not GEMINI_KEY:
        print("❌ Error: Secrets missing! Check your .env file or Codespaces Secrets.")
    else:
        app = ApplicationBuilder().token(TG_TOKEN).build()
        app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
        print("🤖 Bot is waking up...")
        app.run_polling()