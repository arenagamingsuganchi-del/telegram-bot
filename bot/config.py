import os
import logging

BOT_TOKEN = os.environ.get("BOT_TOKEN", "").strip()
ADMIN_ID_RAW = os.environ.get("ADMIN_ID", "0").strip()

try:
    ADMIN_ID = int(ADMIN_ID_RAW)
except ValueError:
    ADMIN_ID = 0

DB_PATH = os.environ.get("DB_PATH", "bot.db")

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.0-flash").strip()
AI_HISTORY_LIMIT = int(os.environ.get("AI_HISTORY_LIMIT", "10"))
AI_DAILY_LIMIT = int(os.environ.get("AI_DAILY_LIMIT", "20"))

LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO").upper()

logging.basicConfig(
    level=LOG_LEVEL,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("bot")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN environment variable is not set")
if not ADMIN_ID:
    logger.warning("ADMIN_ID is not set or invalid — admin features will be disabled")
