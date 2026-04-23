"""Bilingual UI strings (Uzbek / Russian)."""

TEXTS = {
    "uz": {
        "choose_language": "🌐 Tilni tanlang / Выберите язык:",
        "language_set": "✅ Til o‘rnatildi: O‘zbekcha",
        "welcome": (
            "👋 Assalomu alaykum, {name}!\n\n"
            "Men — sizning AI yordamchingizman. 🤖\n"
            "Bu yerda siz zamonaviy <b>AI xizmatlar</b>i bilan tanishishingiz "
            "va o‘zingizga mos yechimni topishingiz mumkin.\n\n"
            "Quyidagi menyudan kerakli bo‘limni tanlang 👇"
        ),
        "menu_services": "🧠 Xizmatlar",
        "menu_about": "ℹ️ Biz haqimizda",
        "menu_contact": "📞 Aloqa",
        "menu_order": "🛒 Buyurtma berish",
        "menu_change_lang": "🌐 Tilni o‘zgartirish",
        "services_title": "🧠 <b>Bizning AI xizmatlarimiz:</b>\n\nQuyidagilardan birini tanlang:",
        "services_empty": "Hozircha xizmatlar mavjud emas. Tez orada qo‘shamiz.",
        "service_card": (
            "<b>{name}</b>\n\n"
            "{description}\n\n"
            "💰 Narxi: <b>{price}</b>"
        ),
        "btn_order_this": "🛒 Buyurtma berish",
        "btn_back": "⬅️ Orqaga",
        "about": (
            "🚀 <b>Biz haqimizda</b>\n\n"
            "Biz zamonaviy AI xizmatlarini taklif qilamiz. Sizning biznesingizni "
            "rivojlantirish uchun eng samarali yechimlarni taqdim etamiz.\n\n"
            "📞 Telefon: +998940774000\n"
            "💬 Telegram: @qaxxarov_98"
        ),
        "contact": (
            "📞 <b>Biz bilan bog‘laning</b>\n\n"
            "• Telefon: +998940774000\n"
            "• Telegram: @qaxxarov_98\n\n"
            "Savollaringiz bo‘lsa — bemalol yozing, tezda javob beramiz."
        ),
        "order_intro": (
            "📝 Ajoyib tanlov! Buyurtmani rasmiylashtirish uchun bir necha "
            "savolga javob bering.\n\n"
            "Avval <b>ismingiz</b>ni yozing:"
        ),
        "order_ask_contact": (
            "Rahmat, {name}! Endi <b>aloqa ma’lumoti</b>ngizni yuboring "
            "(telefon raqam yoki Telegram username)."
        ),
        "order_ask_details": (
            "Yaxshi. Endi qisqacha <b>buyurtma tafsilotlari</b>ni yozing — "
            "qanday xizmat kerakligi va qo‘shimcha izohlar."
        ),
        "order_no_service": "Iltimos, avval xizmatlardan birini tanlang.",
        "order_saved": (
            "✅ <b>Buyurtmangiz qabul qilindi!</b>\n\n"
            "Tez orada admin siz bilan bog‘lanadi.\n"
            "Bizni tanlaganingiz uchun rahmat 🙏"
        ),
        "cancel": "❌ Bekor qilindi.",
        "btn_cancel": "❌ Bekor qilish",
        # Admin
        "admin_only": "Bu buyruq faqat admin uchun.",
        "admin_panel": "🛠 <b>Admin panel</b>\n\nKerakli amalni tanlang:",
        "admin_stats": "📊 Statistika",
        "admin_broadcast": "📢 Xabar yuborish",
        "admin_services": "🧠 Xizmatlarni boshqarish",
        "admin_orders": "📦 Buyurtmalar",
        "admin_stats_text": (
            "📊 <b>Statistika</b>\n\n"
            "👥 Foydalanuvchilar: <b>{users}</b>\n"
            "📦 Buyurtmalar: <b>{orders}</b>\n"
            "🧠 Xizmatlar: <b>{services}</b>"
        ),
        "admin_broadcast_ask": "Yubormoqchi bo‘lgan xabarni yozing:",
        "admin_broadcast_done": "✅ Yuborildi: {ok} ta, xato: {fail} ta.",
        "admin_services_list": "🧠 <b>Xizmatlar:</b>",
        "admin_no_services": "Hech qanday xizmat yo‘q.",
        "admin_add_service": "➕ Qo‘shish",
        "admin_del_service": "🗑 O‘chirish",
        "admin_add_name": "Yangi xizmat <b>nomi</b>ni yuboring:",
        "admin_add_desc": "Endi <b>tavsif</b>ini yuboring:",
        "admin_add_price": "Endi <b>narx</b>ini yuboring (masalan: 500 000 so‘m):",
        "admin_add_done": "✅ Xizmat qo‘shildi.",
        "admin_del_ask": "O‘chirmoqchi bo‘lgan xizmat ID sini yuboring:",
        "admin_del_done": "✅ O‘chirildi.",
        "admin_del_notfound": "Bunday ID topilmadi.",
        "admin_orders_empty": "Buyurtmalar yo‘q.",
        "admin_order_card": (
            "📦 <b>Buyurtma #{id}</b>\n"
            "👤 {name}\n"
            "📞 {contact}\n"
            "🧠 Xizmat: {service}\n"
            "📝 {details}\n"
            "📅 {created}\n"
            "Holati: <b>{status}</b>"
        ),
        "admin_new_order": (
            "🆕 <b>Yangi buyurtma!</b>\n\n"
            "👤 {name}\n"
            "📞 {contact}\n"
            "🧠 Xizmat: <b>{service}</b>\n"
            "📝 {details}\n"
            "🆔 Foydalanuvchi: <code>{user_id}</code>"
        ),
        "btn_approve": "✅ Tasdiqlash",
        "btn_reject": "❌ Rad etish",
        "user_order_approved": "✅ Buyurtmangiz tasdiqlandi! Admin tez orada bog‘lanadi.",
        "user_order_rejected": "❌ Afsus, buyurtmangiz rad etildi.",
        "order_status_new": "yangi",
        "order_status_approved": "tasdiqlangan",
        "order_status_rejected": "rad etilgan",
        "unknown": "Iltimos, menyudagi tugmalardan foydalaning.",
        "btn_order_now": "🛒 Hozir buyurtma berish",
        "btn_call_admin": "📞 Adminni chaqirish",
        "admin_call_sent": "✅ Admin sizga tez orada yozadi.",
        "ai_limit_reached": "⏳ Bugungi AI suhbat limiti tugadi ({limit} ta xabar/kun).\n\nIltimos, ertaga qayta urinib ko'ring yoki to'g'ridan-to'g'ri admin bilan bog'laning.",
        "admin_new_call": (
            "📞 <b>Mijoz admin bilan bog‘lanmoqchi</b>\n\n"
            "👤 {name}\n"
            "🆔 <code>{user_id}</code>\n"
            "👤 @{username}\n"
            "📞 {phone}\n\n"
            "💬 <b>So‘nggi xabar:</b>\n<i>{last_msg}</i>"
        ),
        "admin_clients": "👥 Mijozlar",
        "admin_clients_empty": "Hozircha mijoz yo‘q.",
        "admin_clients_title": "👥 <b>Mijozlar ro‘yxati</b>\n🔴 — yangi murojaatlar bor",
        "admin_client_card": (
            "👤 <b>{name}</b>\n"
            "🆔 <code>{user_id}</code> | @{username}\n"
            "📞 {phone}\n"
            "🕒 Ro‘yxatdan o‘tgan: {created}\n\n"
            "📦 <b>Buyurtmalar ({orders_n}):</b>\n{orders}\n\n"
            "📞 <b>Murojaatlar ({reqs_n}):</b>\n{reqs}"
        ),
        "admin_no_orders": "— yo‘q —",
        "admin_no_reqs": "— yo‘q —",
        "btn_reply": "✍️ Javob yozish",
        "btn_open_chat": "💬 Chat ochish",
        "btn_resolve": "✅ Hal qilindi",
        "btn_resolve_all": "✅ Barchasini hal qilingan deb belgilash",
        "admin_reply_ask": "Mijozga yubormoqchi bo‘lgan xabarni yozing:",
        "admin_reply_sent": "✅ Mijozga yuborildi.",
        "admin_reply_failed": "❌ Yuborib bo‘lmadi: {err}",
        "admin_resolved": "✅ Hal qilindi deb belgilandi.",
        "user_admin_reply": "💬 <b>Admin javobi:</b>\n\n{text}",
        "request_status_open": "🔴 ochiq",
        "request_status_resolved": "✅ hal qilindi",
        "request_type_admin_call": "📞 Admin chaqiruv",
        "request_type_order": "🛒 Buyurtma",
        "ai_thinking": "✍️ O‘ylayapman...",
    },
    "ru": {
        "choose_language": "🌐 Tilni tanlang / Выберите язык:",
        "language_set": "✅ Язык установлен: Русский",
        "welcome": (
            "👋 Здравствуйте, {name}!\n\n"
            "Я — ваш AI-ассистент. 🤖\n"
            "Здесь вы можете ознакомиться с современными <b>AI-услугами</b> "
            "и подобрать решение под ваши задачи.\n\n"
            "Выберите нужный раздел в меню ниже 👇"
        ),
        "menu_services": "🧠 Услуги",
        "menu_about": "ℹ️ О нас",
        "menu_contact": "📞 Контакты",
        "menu_order": "🛒 Заказать",
        "menu_change_lang": "🌐 Сменить язык",
        "services_title": "🧠 <b>Наши AI-услуги:</b>\n\nВыберите одну из них:",
        "services_empty": "Услуг пока нет. Скоро добавим.",
        "service_card": (
            "<b>{name}</b>\n\n"
            "{description}\n\n"
            "💰 Цена: <b>{price}</b>"
        ),
        "btn_order_this": "🛒 Заказать",
        "btn_back": "⬅️ Назад",
        "about": (
            "🚀 <b>О нас</b>\n\n"
            "Мы предлагаем современные AI-услуги. Помогаем развивать ваш бизнес "
            "с помощью эффективных решений.\n\n"
            "📞 Телефон: +998940774000\n"
            "💬 Telegram: @qaxxarov_98"
        ),
        "contact": (
            "📞 <b>Свяжитесь с нами</b>\n\n"
            "• Телефон: +998940774000\n"
            "• Telegram: @qaxxarov_98\n\n"
            "Если есть вопросы — пишите, ответим быстро."
        ),
        "order_intro": (
            "📝 Отличный выбор! Чтобы оформить заказ, ответьте на несколько вопросов.\n\n"
            "Сначала напишите <b>ваше имя</b>:"
        ),
        "order_ask_contact": (
            "Спасибо, {name}! Теперь отправьте <b>контактные данные</b> "
            "(номер телефона или Telegram username)."
        ),
        "order_ask_details": (
            "Хорошо. Теперь коротко опишите <b>детали заказа</b> — "
            "какая услуга нужна и дополнительные пожелания."
        ),
        "order_no_service": "Сначала выберите одну из услуг, пожалуйста.",
        "order_saved": (
            "✅ <b>Ваш заказ принят!</b>\n\n"
            "Администратор скоро свяжется с вами.\n"
            "Спасибо, что выбрали нас 🙏"
        ),
        "cancel": "❌ Отменено.",
        "btn_cancel": "❌ Отмена",
        # Admin
        "admin_only": "Эта команда только для администратора.",
        "admin_panel": "🛠 <b>Админ-панель</b>\n\nВыберите действие:",
        "admin_stats": "📊 Статистика",
        "admin_broadcast": "📢 Рассылка",
        "admin_services": "🧠 Управление услугами",
        "admin_orders": "📦 Заказы",
        "admin_stats_text": (
            "📊 <b>Статистика</b>\n\n"
            "👥 Пользователи: <b>{users}</b>\n"
            "📦 Заказы: <b>{orders}</b>\n"
            "🧠 Услуги: <b>{services}</b>"
        ),
        "admin_broadcast_ask": "Напишите сообщение для рассылки:",
        "admin_broadcast_done": "✅ Отправлено: {ok}, ошибок: {fail}.",
        "admin_services_list": "🧠 <b>Услуги:</b>",
        "admin_no_services": "Услуг пока нет.",
        "admin_add_service": "➕ Добавить",
        "admin_del_service": "🗑 Удалить",
        "admin_add_name": "Отправьте <b>название</b> новой услуги:",
        "admin_add_desc": "Теперь отправьте <b>описание</b>:",
        "admin_add_price": "Теперь отправьте <b>цену</b> (например: 500 000 сум):",
        "admin_add_done": "✅ Услуга добавлена.",
        "admin_del_ask": "Отправьте ID услуги для удаления:",
        "admin_del_done": "✅ Удалено.",
        "admin_del_notfound": "Такой ID не найден.",
        "admin_orders_empty": "Заказов нет.",
        "admin_order_card": (
            "📦 <b>Заказ #{id}</b>\n"
            "👤 {name}\n"
            "📞 {contact}\n"
            "🧠 Услуга: {service}\n"
            "📝 {details}\n"
            "📅 {created}\n"
            "Статус: <b>{status}</b>"
        ),
        "admin_new_order": (
            "🆕 <b>Новый заказ!</b>\n\n"
            "👤 {name}\n"
            "📞 {contact}\n"
            "🧠 Услуга: <b>{service}</b>\n"
            "📝 {details}\n"
            "🆔 Пользователь: <code>{user_id}</code>"
        ),
        "btn_approve": "✅ Подтвердить",
        "btn_reject": "❌ Отклонить",
        "user_order_approved": "✅ Ваш заказ подтверждён! Администратор свяжется с вами в ближайшее время.",
        "user_order_rejected": "❌ К сожалению, ваш заказ отклонён.",
        "order_status_new": "новый",
        "order_status_approved": "подтверждён",
        "order_status_rejected": "отклонён",
        "unknown": "Пожалуйста, используйте кнопки меню.",
        "btn_order_now": "🛒 Заказать сейчас",
        "btn_call_admin": "📞 Позвать админа",
        "admin_call_sent": "✅ Админ свяжется с вами в ближайшее время.",
        "ai_limit_reached": "⏳ Дневной лимит общения с AI исчерпан ({limit} сообщений/день).\n\nПожалуйста, попробуйте завтра или свяжитесь с админом напрямую.",
        "admin_new_call": (
            "📞 <b>Клиент хочет связаться с админом</b>\n\n"
            "👤 {name}\n"
            "🆔 <code>{user_id}</code>\n"
            "👤 @{username}\n"
            "📞 {phone}\n\n"
            "💬 <b>Последнее сообщение:</b>\n<i>{last_msg}</i>"
        ),
        "admin_clients": "👥 Клиенты",
        "admin_clients_empty": "Пока нет клиентов.",
        "admin_clients_title": "👥 <b>Список клиентов</b>\n🔴 — есть новые обращения",
        "admin_client_card": (
            "👤 <b>{name}</b>\n"
            "🆔 <code>{user_id}</code> | @{username}\n"
            "📞 {phone}\n"
            "🕒 Зарегистрирован: {created}\n\n"
            "📦 <b>Заказы ({orders_n}):</b>\n{orders}\n\n"
            "📞 <b>Обращения ({reqs_n}):</b>\n{reqs}"
        ),
        "admin_no_orders": "— нет —",
        "admin_no_reqs": "— нет —",
        "btn_reply": "✍️ Ответить",
        "btn_open_chat": "💬 Открыть чат",
        "btn_resolve": "✅ Решено",
        "btn_resolve_all": "✅ Отметить всё решённым",
        "admin_reply_ask": "Напишите сообщение для клиента:",
        "admin_reply_sent": "✅ Отправлено клиенту.",
        "admin_reply_failed": "❌ Не удалось отправить: {err}",
        "admin_resolved": "✅ Отмечено как решённое.",
        "user_admin_reply": "💬 <b>Ответ админа:</b>\n\n{text}",
        "request_status_open": "🔴 открыт",
        "request_status_resolved": "✅ решён",
        "request_type_admin_call": "📞 Вызов админа",
        "request_type_order": "🛒 Заказ",
        "ai_thinking": "✍️ Думаю...",
    },
}


def t(lang: str, key: str, **kwargs) -> str:
    """Translate a key for the given language with optional formatting."""
    lang = lang if lang in TEXTS else "uz"
    template = TEXTS[lang].get(key) or TEXTS["uz"].get(key, key)
    if kwargs:
        try:
            return template.format(**kwargs)
        except (KeyError, IndexError):
            return template
    return template
