import asyncio
import os
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from dotenv import load_dotenv
from groq import AsyncGroq
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

BASE_DIR = Path(__file__).parent
load_dotenv(BASE_DIR / ".env")

def require_env(key):
    val = os.environ.get(key)
    if not val:
        print(f"Error: {key} is missing from .env")
        sys.exit(1)
    return val

token   = require_env("TELEGRAM_BOT_TOKEN")
chat_id = require_env("MY_CHAT_ID")
groq_key = require_env("GROQ_API_KEY")

with open(BASE_DIR / "soul.md") as f: soul = f.read()
with open(BASE_DIR / "rules.md") as f: rules = f.read()
system_prompt = soul + "\n\n" + rules

MAX_HISTORY = 20

groq = AsyncGroq(api_key=groq_key)
history = []  # list of {"role": "user"|"assistant", "content": str}

async def ask_groq(user_text):
    IST = ZoneInfo("Asia/Kolkata")
    now = datetime.now(IST)
    prefix = now.strftime("[%a %-d %b %Y, %I:%M %p]")
    message = f"{prefix}\n{user_text}"
    messages = [{"role": "system", "content": system_prompt}] + history + [{"role": "user", "content": message}]
    delays = [2, 4, 8]
    for attempt in range(4):
        try:
            resp = await groq.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=messages,
            )
            reply_text = resp.choices[0].message.content
            history.append({"role": "user", "content": message})
            history.append({"role": "assistant", "content": reply_text})
            if len(history) > MAX_HISTORY:
                del history[:len(history) - MAX_HISTORY]
            return reply_text
        except Exception as e:
            status = getattr(e, "status_code", None)
            if attempt < 3 and (status == 429 or status is None or status >= 500):
                await asyncio.sleep(delays[attempt])
            else:
                raise
    raise RuntimeError("all retries failed")

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        text = await ask_groq(update.message.text)
    except Exception:
        text = "brain's lagging. try again in a minute."
    await update.message.reply_text(text)

app = ApplicationBuilder().token(token).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND & filters.Chat(int(chat_id)), reply))

print("peter is running")
app.run_polling()
