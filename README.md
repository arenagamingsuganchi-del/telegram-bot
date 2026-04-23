# AI Sales Telegram Bot

Bilingual UZ/RU Telegram bot built with aiogram 3 + SQLite + Google Gemini.

## Deploy on Railway

1. Push this repo to GitHub.
2. Go to [railway.app](https://railway.app) → New Project → Deploy from GitHub repo.
3. Add these environment variables in **Variables** tab:
   - `BOT_TOKEN` — your Telegram bot token
   - `ADMIN_ID` — your Telegram user ID (numeric)
   - `GEMINI_API_KEY` — your Google AI Studio API key
   - `AI_DAILY_LIMIT` — (optional) daily AI messages per user, default `20`
4. Deploy. The bot will start polling automatically and run 24/7.

## Local run

```bash
pip install -r requirements.txt
export BOT_TOKEN=...
export ADMIN_ID=...
export GEMINI_API_KEY=...
python -m bot.main
```
