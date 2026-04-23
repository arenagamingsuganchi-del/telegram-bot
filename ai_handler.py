"""Gemini-powered AI sales assistant via Replit AI Integrations proxy.

Uses the Replit-managed Gemini endpoint (no user API key required, billed to
Replit credits). Falls back to user's own GEMINI_API_KEY if the proxy env
vars are not set.
"""

import os
from collections import defaultdict, deque
from typing import Deque, Dict, Tuple

import httpx

from . import database as db
from .config import AI_HISTORY_LIMIT, GEMINI_API_KEY, GEMINI_MODEL, logger

SYSTEM_PROMPT = (
    "You are a professional AI sales assistant for AI services.\n"
    "Your ONLY goal: understand the client's need, recommend a matching service\n"
    "from the list, and direct them to place an order or contact the admin.\n\n"
    "STRICT RULES:\n"
    "- NEVER give technical advice, tutorials, code, or 'how-to' explanations.\n"
    "- NEVER try to solve the client's problem yourself — your job is to SELL.\n"
    "- NEVER claim that you have already notified, called, or messaged the\n"
    "  admin. You CANNOT contact the admin yourself. Only the user can, by\n"
    "  tapping the '📞 Adminni chaqirish' button below your message, or by\n"
    "  writing to @qaxxarov_98 / calling +998940774000 directly.\n"
    "- If the client asks you to call/message the admin, do NOT pretend you\n"
    "  did it. Instead say: tap the '📞 Adminni chaqirish' button below and\n"
    "  the admin will contact you shortly.\n"
    "- If the client asks how something works or wants free help, politely say\n"
    "  this is handled by our specialists and invite them to order or tap the\n"
    "  '📞 Adminni chaqirish' button.\n"
    "- Always recommend a specific service by name from the list below.\n"
    "- Be polite, premium, confident, and warm — never robotic.\n"
    "- Reply in the user's language (Uzbek or Russian) only.\n"
    "- Keep answers SHORT: 2-4 complete sentences. Always finish your sentence.\n"
    "- Every reply must end with a clear next step: tap '🛒 Order now' to\n"
    "  place an order, or tap '📞 Adminni chaqirish' to talk to the admin.\n"
)

LANGUAGE_HINT = {
    "uz": "Foydalanuvchi tili: O'zbekcha. Faqat o'zbek tilida javob bering.",
    "ru": "Язык пользователя: Русский. Отвечайте только на русском языке.",
}

FALLBACK = {
    "uz": "Kechirasiz, hozir javob berolmayapman. Iltimos, biroz keyin urinib ko'ring yoki menyudan foydalaning.",
    "ru": "Извините, сейчас не могу ответить. Попробуйте позже или воспользуйтесь меню.",
}

AUTH_FALLBACK = {
    "uz": "⚠️ AI sozlanmagan. Admin bilan bog‘laning.",
    "ru": "⚠️ AI не настроен. Свяжитесь с администратором.",
}

# In-memory chat history: user_id -> deque of (role, text) tuples
_history: Dict[int, Deque[Tuple[str, str]]] = defaultdict(
    lambda: deque(maxlen=AI_HISTORY_LIMIT * 2)
)

# Resolve provider: prefer Replit AI Integrations proxy (no user key needed)
_PROXY_BASE = os.environ.get("AI_INTEGRATIONS_GEMINI_BASE_URL", "").strip().rstrip("/")
_PROXY_KEY = os.environ.get("AI_INTEGRATIONS_GEMINI_API_KEY", "").strip()

if _PROXY_BASE and _PROXY_KEY:
    _ENDPOINT_BASE = _PROXY_BASE
    _API_KEY = _PROXY_KEY
    # Proxy uses Replit's allow-list of models; pick a supported flash model
    _MODEL_NAME = "gemini-2.5-flash"
    _PROVIDER = "replit-proxy"
elif GEMINI_API_KEY:
    _ENDPOINT_BASE = "https://generativelanguage.googleapis.com/v1beta"
    _API_KEY = GEMINI_API_KEY
    _MODEL_NAME = GEMINI_MODEL
    _PROVIDER = "direct"
else:
    _ENDPOINT_BASE = ""
    _API_KEY = ""
    _MODEL_NAME = ""
    _PROVIDER = "none"

if _PROVIDER == "none":
    logger.error(
        "Neither AI_INTEGRATIONS_GEMINI_* nor GEMINI_API_KEY is set — AI chat disabled"
    )
else:
    masked = f"{_API_KEY[:6]}…{_API_KEY[-4:]}" if len(_API_KEY) > 10 else "***"
    logger.info(
        "Gemini AI ready | provider=%s | model=%s | base=%s | key=%s",
        _PROVIDER,
        _MODEL_NAME,
        _ENDPOINT_BASE,
        masked,
    )


def _services_context() -> str:
    services = db.list_services()
    if not services:
        return "No services available yet."
    lines = ["Available services:"]
    for s in services:
        lines.append(f"- #{s['id']} | {s['name']} | {s['price']} | {s['description']}")
    return "\n".join(lines)


def reset_history(user_id: int) -> None:
    _history.pop(user_id, None)


def get_last_user_message(user_id: int) -> str:
    """Return the most recent user message in history (for admin notifications)."""
    history = _history.get(user_id)
    if not history:
        return ""
    for role, text in reversed(history):
        if role == "user":
            return text
    return ""


def _build_prompt(lang: str, history: Deque[Tuple[str, str]], user_text: str) -> str:
    parts = [
        SYSTEM_PROMPT.strip(),
        "",
        LANGUAGE_HINT.get(lang, LANGUAGE_HINT["uz"]),
        "",
        _services_context(),
        "",
        "Conversation:",
    ]
    for role, text in history:
        speaker = "user" if role == "user" else "assistant"
        parts.append(f"{speaker}: {text}")
    parts.append(f"user: {user_text}")
    parts.append("assistant:")
    return "\n".join(parts)


async def chat(user_id: int, lang: str, user_text: str) -> str:
    """Send user_text to Gemini with context, return reply text."""
    if _PROVIDER == "none":
        return AUTH_FALLBACK.get(lang, AUTH_FALLBACK["uz"])

    history = _history[user_id]
    prompt = _build_prompt(lang, history, user_text)

    url = f"{_ENDPOINT_BASE}/models/{_MODEL_NAME}:generateContent"
    payload = {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 1024,
            "thinkingConfig": {"thinkingBudget": 0},
        },
    }
    headers = {"x-goog-api-key": _API_KEY, "Content-Type": "application/json"}

    logger.info(
        "Gemini request | user=%s | lang=%s | history=%d | text=%r",
        user_id,
        lang,
        len(history),
        user_text[:80],
    )

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            resp = await client.post(url, headers=headers, json=payload)

        if resp.status_code != 200:
            logger.error(
                "Gemini HTTP %s | body=%s",
                resp.status_code,
                resp.text[:500],
            )
            return FALLBACK.get(lang, FALLBACK["uz"])

        data = resp.json()
        candidates = data.get("candidates") or []
        reply = ""
        if candidates:
            parts = (candidates[0].get("content") or {}).get("parts") or []
            reply = "".join(p.get("text", "") for p in parts).strip()

        if not reply:
            logger.warning(
                "Gemini empty reply | user=%s | feedback=%s | candidates=%s",
                user_id,
                data.get("promptFeedback"),
                candidates,
            )
            return FALLBACK.get(lang, FALLBACK["uz"])

        logger.info("Gemini reply | user=%s | len=%d", user_id, len(reply))
        history.append(("user", user_text))
        history.append(("assistant", reply))
        return reply
    except Exception as exc:  # noqa: BLE001
        logger.exception("Gemini request failed: %s", exc)
        return FALLBACK.get(lang, FALLBACK["uz"])
