"""Order placement flow with FSM."""

from aiogram import Bot, F, Router
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup, Message

from .. import database as db
from ..config import ADMIN_ID, logger
from ..keyboards import cancel_kb, main_menu_kb, order_review_kb, remove_kb
from ..locales import TEXTS, t

router = Router(name="order")


class OrderStates(StatesGroup):
    name = State()
    contact = State()
    details = State()


def _cancel_match():
    values = {TEXTS[l]["btn_cancel"] for l in TEXTS}
    return F.text.in_(values)


def _menu_order_match():
    values = {TEXTS[l]["menu_order"] for l in TEXTS}
    return F.text.in_(values)


@router.message(_cancel_match())
async def cancel_any(message: Message, state: FSMContext) -> None:
    lang = db.get_language(message.from_user.id) if message.from_user else "uz"
    await state.clear()
    await message.answer(t(lang, "cancel"), reply_markup=main_menu_kb(lang))


@router.callback_query(F.data.startswith("order:"))
async def cb_order_start(query: CallbackQuery, state: FSMContext) -> None:
    if not query.data or not query.from_user or not query.message:
        return
    try:
        sid = int(query.data.split(":", 1)[1])
    except ValueError:
        await query.answer()
        return
    svc = db.get_service(sid)
    lang = db.get_language(query.from_user.id)
    if not svc:
        await query.answer(t(lang, "order_no_service"), show_alert=True)
        return

    await state.update_data(service_id=sid, service_name=svc["name"])
    await state.set_state(OrderStates.name)
    await query.message.answer(t(lang, "order_intro"), reply_markup=cancel_kb(lang),
                               parse_mode="HTML")
    await query.answer()


@router.message(_menu_order_match())
async def menu_order(message: Message, state: FSMContext) -> None:
    """Generic 'Order' button — pick first service if user didn't choose one."""
    lang = db.get_language(message.from_user.id) if message.from_user else "uz"
    services = db.list_services()
    if not services:
        await message.answer(t(lang, "services_empty"))
        return
    svc = services[0]
    await state.update_data(service_id=svc["id"], service_name=svc["name"])
    await state.set_state(OrderStates.name)
    await message.answer(t(lang, "order_intro"), reply_markup=cancel_kb(lang),
                         parse_mode="HTML")


@router.message(OrderStates.name)
async def step_name(message: Message, state: FSMContext) -> None:
    lang = db.get_language(message.from_user.id) if message.from_user else "uz"
    name = (message.text or "").strip()
    if not name:
        return
    await state.update_data(name=name)
    await state.set_state(OrderStates.contact)
    await message.answer(t(lang, "order_ask_contact", name=name),
                         reply_markup=cancel_kb(lang), parse_mode="HTML")


@router.message(OrderStates.contact)
async def step_contact(message: Message, state: FSMContext) -> None:
    lang = db.get_language(message.from_user.id) if message.from_user else "uz"
    contact = (message.text or "").strip()
    if not contact:
        return
    await state.update_data(contact=contact)
    await state.set_state(OrderStates.details)
    await message.answer(t(lang, "order_ask_details"),
                         reply_markup=cancel_kb(lang), parse_mode="HTML")


@router.message(OrderStates.details)
async def step_details(message: Message, state: FSMContext, bot: Bot) -> None:
    if not message.from_user:
        return
    lang = db.get_language(message.from_user.id)
    details = (message.text or "").strip()
    data = await state.get_data()

    order_id = db.create_order(
        user_id=message.from_user.id,
        service_id=data.get("service_id"),
        name=data.get("name", ""),
        contact=data.get("contact", ""),
        details=details,
    )
    db.add_request(
        message.from_user.id,
        "order",
        summary=f"{data.get('service_name', '—')}: {details}",
        order_id=order_id,
    )
    await state.clear()

    await message.answer(t(lang, "order_saved"),
                         reply_markup=main_menu_kb(lang), parse_mode="HTML")

    # Notify admin with approve/reject + reply + open-chat buttons
    if ADMIN_ID:
        text = t(
            lang,
            "admin_new_order",
            name=data.get("name", ""),
            contact=data.get("contact", ""),
            service=data.get("service_name", "—"),
            details=details,
            user_id=message.from_user.id,
        )
        base_kb = order_review_kb(order_id, "uz")
        extra_rows = [
            [
                InlineKeyboardButton(
                    text=t("uz", "btn_reply"),
                    callback_data=f"adm:reply:{message.from_user.id}",
                ),
                InlineKeyboardButton(
                    text=t("uz", "btn_open_chat"),
                    url=f"tg://user?id={message.from_user.id}",
                ),
            ]
        ]
        kb = InlineKeyboardMarkup(inline_keyboard=base_kb.inline_keyboard + extra_rows)
        try:
            await bot.send_message(
                ADMIN_ID, text, reply_markup=kb, parse_mode="HTML"
            )
        except Exception as exc:  # noqa: BLE001
            logger.error("Failed to notify admin: %s", exc)


@router.callback_query(F.data.startswith("ord:"))
async def cb_order_decision(query: CallbackQuery, bot: Bot) -> None:
    if not query.data or not query.from_user:
        return
    if query.from_user.id != ADMIN_ID:
        await query.answer()
        return
    parts = query.data.split(":")
    if len(parts) != 3:
        await query.answer()
        return
    _, action, sid = parts
    try:
        order_id = int(sid)
    except ValueError:
        await query.answer()
        return

    status = "approved" if action == "approve" else "rejected"
    user_id = db.update_order_status(order_id, status)

    if user_id:
        lang = db.get_language(user_id)
        msg_key = "user_order_approved" if status == "approved" else "user_order_rejected"
        try:
            await bot.send_message(user_id, t(lang, msg_key))
        except Exception as exc:  # noqa: BLE001
            logger.error("Failed to message user %s: %s", user_id, exc)

    if query.message:
        try:
            await query.message.edit_reply_markup(reply_markup=None)
        except Exception:  # noqa: BLE001
            pass
    await query.answer("OK")
