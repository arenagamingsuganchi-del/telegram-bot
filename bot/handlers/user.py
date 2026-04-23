"""User-facing handlers: language selection, menu, services, info."""

from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import CallbackQuery, Message

from aiogram.enums import ChatAction
from aiogram.fsm.context import FSMContext

from .. import ai_handler, database as db
from ..keyboards import (
    language_kb,
    main_menu_kb,
    quick_order_kb,
    service_detail_kb,
    services_kb,
)
from ..locales import TEXTS, t

router = Router(name="user")


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    user = message.from_user
    if not user:
        return
    db.upsert_user(user.id, user.username, user.full_name)
    await message.answer(TEXTS["uz"]["choose_language"], reply_markup=language_kb())


@router.callback_query(F.data.startswith("lang:"))
async def cb_set_language(query: CallbackQuery) -> None:
    if not query.data or not query.from_user or not query.message:
        return
    lang = query.data.split(":", 1)[1]
    if lang not in TEXTS:
        lang = "uz"
    db.set_language(query.from_user.id, lang)

    await query.message.edit_text(t(lang, "language_set"))
    await query.message.answer(
        t(lang, "welcome", name=query.from_user.full_name),
        reply_markup=main_menu_kb(lang),
        parse_mode="HTML",
    )
    await query.answer()


def _lang_for(message: Message) -> str:
    return db.get_language(message.from_user.id) if message.from_user else "uz"


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    lang = _lang_for(message)
    await message.answer(t(lang, "welcome", name=message.from_user.full_name),
                         reply_markup=main_menu_kb(lang), parse_mode="HTML")


# --- Menu buttons (matched per-language) ---

def _menu_match(key: str):
    values = {TEXTS[l][key] for l in TEXTS}
    return F.text.in_(values)


@router.message(_menu_match("menu_change_lang"))
async def menu_change_lang(message: Message) -> None:
    await message.answer(TEXTS["uz"]["choose_language"], reply_markup=language_kb())


@router.message(_menu_match("menu_about"))
async def menu_about(message: Message) -> None:
    lang = _lang_for(message)
    await message.answer(t(lang, "about"), parse_mode="HTML")


@router.message(_menu_match("menu_contact"))
async def menu_contact(message: Message) -> None:
    lang = _lang_for(message)
    await message.answer(t(lang, "contact"), parse_mode="HTML")


@router.message(_menu_match("menu_services"))
async def menu_services(message: Message) -> None:
    lang = _lang_for(message)
    services = db.list_services()
    if not services:
        await message.answer(t(lang, "services_empty"))
        return
    await message.answer(
        t(lang, "services_title"),
        reply_markup=services_kb(services, lang),
        parse_mode="HTML",
    )


@router.callback_query(F.data.startswith("svc:"))
async def cb_service(query: CallbackQuery) -> None:
    if not query.data or not query.from_user or not query.message:
        return
    lang = db.get_language(query.from_user.id)
    arg = query.data.split(":", 1)[1]

    if arg == "back":
        services = db.list_services()
        await query.message.edit_text(
            t(lang, "services_title"),
            reply_markup=services_kb(services, lang),
            parse_mode="HTML",
        )
        await query.answer()
        return

    try:
        sid = int(arg)
    except ValueError:
        await query.answer()
        return

    svc = db.get_service(sid)
    if not svc:
        await query.answer()
        return

    await query.message.edit_text(
        t(lang, "service_card", name=svc["name"], description=svc["description"], price=svc["price"]),
        reply_markup=service_detail_kb(sid, lang),
        parse_mode="HTML",
    )
    await query.answer()


@router.callback_query(F.data == "ai:call_admin")
async def cb_ai_call_admin(query: CallbackQuery) -> None:
    """User tapped 'Call admin' under an AI reply — actually notify the admin."""
    from ..config import ADMIN_ID
    from ..keyboards import admin_request_kb

    if not query.from_user or not query.message:
        return
    user = query.from_user
    lang = db.get_language(user.id)

    last_msg = ai_handler.get_last_user_message(user.id) or "—"
    # Latest known phone from past orders
    orders = db.get_user_orders(user.id)
    phone = orders[0]["contact"] if orders else "—"

    req_id = db.add_request(user.id, "admin_call", summary=last_msg)

    if ADMIN_ID:
        try:
            await query.message.bot.send_message(
                ADMIN_ID,
                t(
                    "uz",
                    "admin_new_call",
                    name=user.full_name or "—",
                    user_id=user.id,
                    username=user.username or "—",
                    phone=phone,
                    last_msg=(last_msg[:300] or "—"),
                ),
                reply_markup=admin_request_kb(req_id, user.id, "uz"),
                parse_mode="HTML",
            )
        except Exception as exc:  # noqa: BLE001
            logger.error("admin_new_call notify failed: %s", exc)

    await query.message.answer(t(lang, "admin_call_sent"))
    await query.answer()


@router.callback_query(F.data == "ai:order")
async def cb_ai_order(query: CallbackQuery) -> None:
    """User tapped 'Order now' under an AI reply — show services list."""
    if not query.from_user or not query.message:
        return
    lang = db.get_language(query.from_user.id)
    services = db.list_services()
    if not services:
        await query.message.answer(t(lang, "services_empty"))
    else:
        await query.message.answer(
            t(lang, "services_title"),
            reply_markup=services_kb(services, lang),
            parse_mode="HTML",
        )
    await query.answer()


@router.message(F.text & ~F.text.startswith("/"))
async def ai_chat(message: Message, state: FSMContext) -> None:
    """Free-text messages → OpenAI sales assistant.

    Skipped automatically while the user is in an FSM flow (order/admin),
    because those routers run before this one and consume the message.
    """
    if not message.from_user or not message.text:
        return
    # Safety: if somehow a state is active, don't hijack it.
    if await state.get_state():
        return

    from ..config import ADMIN_ID, AI_DAILY_LIMIT

    lang = db.get_language(message.from_user.id)

    # Daily AI limit (admin is exempt)
    if message.from_user.id != ADMIN_ID and AI_DAILY_LIMIT > 0:
        used = db.get_ai_usage(message.from_user.id)
        if used >= AI_DAILY_LIMIT:
            await message.answer(
                t(lang, "ai_limit_reached", limit=AI_DAILY_LIMIT),
                reply_markup=quick_order_kb(lang),
            )
            return
        db.incr_ai_usage(message.from_user.id)

    try:
        await message.bot.send_chat_action(message.chat.id, ChatAction.TYPING)
    except Exception:  # noqa: BLE001
        pass

    reply = await ai_handler.chat(message.from_user.id, lang, message.text)
    await message.answer(reply, reply_markup=quick_order_kb(lang))


@router.message()
async def fallback(message: Message) -> None:
    """Non-text messages (stickers, photos, etc.)."""
    lang = _lang_for(message)
    await message.answer(t(lang, "unknown"), reply_markup=main_menu_kb(lang))
