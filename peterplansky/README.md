# 🗓️ Peter

Deadlines show up everywhere: a class group, a lab announcement, an email. You write them somewhere, forget to look, and find out the night before. To-do apps don't help, because they wait for you to open them.

Peter lives in Telegram and texts you first. You tell him what's piling up, and he keeps track of it with you: what to do today, how much, and whether you actually did it. He replies in his own voice, knows the real date and time, remembers the conversation, and only talks to you. Groq's free gpt-oss-120b is his brain. Python handles the time, the memory, and everything else.

*Still being built. Next up: running 24/7, a morning plan and evening check-in, and a task list that carries skipped work forward.*

## How it works

```
You (Telegram) → app.py → Groq → Peter's reply
                   │
                   ├─ ignores anyone who isn't you
                   ├─ adds the current India time
                   └─ adds the last 20 messages
```

## Running it

**1. Clone and enter the folder**
```bash
git clone https://github.com/vaanyaagarwal27/odd-jobs.git
cd odd-jobs/peterplansky
```

**2. Install what it needs**
```bash
python3 -m pip install -r requirements.txt
```

**3. Make a Telegram bot:** message @BotFather, send `/newbot`, and copy the token it gives you. Send your new bot any message, then open `https://api.telegram.org/bot<your-token>/getUpdates` and copy the number after `"chat":{"id":`. Do this before you start Peter. Once he's running, he collects those updates himself and the page shows nothing.

**4. Get a free Groq key from https://console.groq.com (no card) and put all three in a `.env` file in this folder**
```
TELEGRAM_BOT_TOKEN=...
MY_CHAT_ID=...
GROQ_API_KEY=...
```

**5. Run it**
```bash
python3 app.py
```

When it says `peter is running`, text your bot. Stop him with `Ctrl+C`, and restart after any change.

## Dev bot vs real bot

Telegram only lets one running program use a bot token at a time. If the same token runs on your laptop and on a server, they fight over messages. So make a second bot in BotFather for testing. Your laptop's `.env` uses the dev token, and the server uses the real one. Test every change on the dev bot first.

If both bots answer, or Peter replies twice, an old copy is still running. Find it with `ps aux | grep app.py`.

## Make him yours

Edit `soul.md` to change who Peter is: his personality, how he texts, and example conversations, which teach a voice better than descriptions do. Edit `rules.md` to change how he behaves. The rules always win over the personality. Keep both short: they're sent with every message, and Groq's free tier allows 8,000 tokens a minute.

## Notes

Never commit `.env`. Chat memory lives in RAM, so a restart wipes it. That's on purpose: your tasks will live in a database, not in the chat. Memory is capped at 20 messages to stay inside Groq's free limits. Change `MAX_HISTORY` at the top of `app.py`.
