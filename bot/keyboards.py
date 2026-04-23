"""Inline and reply keyboards."""

from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
    ReplyKeyboardRemove,
)

from .locales import t


def language_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🇺🇿 O‘zbekcha", callback_data="lang:uz"),
                InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang:ru"),
            ]
        ]
    )


def main_menu_kb(lang: str) -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text=t(lang, "menu_services")),
                KeyboardButton(text=t(lang, "menu_order")),
            ],
            [
                KeyboardButton(text=t(lang, "menu_about")),
                KeyboardButton(text=t(lang, "menu_contact")),
            ],
            [KeyboardButton(text=t(lang, "menu_change_lang"))],
        ],
        resize_keyboard=True,
    )


def services_kb(services, lang: str) -> InlineKeyboardMarkup:
    rows = [
        [InlineKeyboardButton(text=s["name"], callback_data=f"svc:{s['id']}")]
        for s in services
    ]
    return InlineKeyboardMarkup(inline_keyboard=rows)


def service_detail_kb(service_id: int, lang: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=t(lang, "btn_order_this"), callback_data=f"order:{service_id}"
                )
            ],
            [InlineKeyboardButton(text=t(lang, "btn_back"), callback_data="svc:back")],
        ]
    )


def cancel_kb(lang: str) -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=t(lang, "btn_cancel"))]],
        resize_keyboard=True,
    )


def remove_kb() -> ReplyKeyboardRemove:
    return ReplyKeyboardRemove()


def quick_order_kb(lang: str) -> InlineKeyboardMarkup:
    """Inline 'Order now' + 'Call admin' buttons shown under AI replies."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=t(lang, "btn_order_now"), callback_data="ai:order")],
            [InlineKeyboardButton(text=t(lang, "btn_call_admin"), callback_data="ai:call_admin")],
        ]
    )


def admin_panel_kb(lang: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=t(lang, "admin_stats"), callback_data="admin:stats")],
            [InlineKeyboardButton(text=t(lang, "admin_clients"), callback_data="admin:clients")],
            [InlineKeyboardButton(text=t(lang, "admin_orders"), callback_data="admin:orders")],
            [InlineKeyboardButton(text=t(lang, "admin_services"), callback_data="admin:services")],
            [InlineKeyboardButton(text=t(lang, "admin_broadcast"), callback_data="admin:broadcast")],
        ]
    )


def _open_chat_btn(user_id: int, lang: str) -> InlineKeyboardButton:
    return InlineKeyboardButton(
        text=t(lang, "btn_open_chat"), url=f"tg://user?id={user_id}"
    )


def admin_request_kb(req_id: int, user_id: int, lang: str = "uz") -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=t(lang, "btn_reply"), callback_data=f"adm:reply:{user_id}"
                ),
                _open_chat_btn(user_id, lang),
            ],
            [
                InlineKeyboardButton(
                    text=t(lang, "btn_resolve"), callback_data=f"adm:rreq:{req_id}"
                )
            ],
        ]
    )


def admin_clients_kb(clients, lang: str) -> InlineKeyboardMarkup:
    rows = []
    for c in clients:
        badge = f" 🔴{c['open_count']}" if c["open_count"] else ""
        title = c["full_name"] or (f"@{c['username']}" if c["username"] else str(c["user_id"]))
        rows.append(
            [InlineKeyboardButton(text=f"{title}{badge}", callback_data=f"adm:client:{c['user_id']}")]
        )
    rows.append([InlineKeyboardButton(text=t(lang, "btn_back"), callback_data="adm:clients_back")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def admin_client_detail_kb(user_id: int, lang: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=t(lang, "btn_reply"), callback_data=f"adm:reply:{user_id}"
                ),
                _open_chat_btn(user_id, lang),
            ],
            [
                InlineKeyboardButton(
                    text=t(lang, "btn_resolve_all"),
                    callback_data=f"adm:resolve_all:{user_id}",
                )
            ],
            [InlineKeyboardButton(text=t(lang, "btn_back"), callback_data="admin:clients")],
        ]
    )


def admin_services_kb(lang: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text=t(lang, "admin_add_service"), callback_data="admin:svc_add"),
                InlineKeyboardButton(text=t(lang, "admin_del_service"), callback_data="admin:svc_del"),
            ]
        ]
    )


def order_review_kb(order_id: int, lang: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=t(lang, "btn_approve"), callback_data=f"ord:approve:{order_id}"
                ),
                InlineKeyboardButton(
                    text=t(lang, "btn_reject"), callback_data=f"ord:reject:{order_id}"
                ),
            ]
        ]
    )
