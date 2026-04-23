"""Bot entry point — long polling with auto-reconnect."""

import asyncio

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.fsm.storage.memory import MemoryStorage

from .config import BOT_TOKEN, logger
from .database import init_db
from .handlers import get_root_router


async def main() -> None:
    init_db()

    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode="HTML"),
    )
    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(get_root_router())

    me = await bot.get_me()
    logger.info("Bot started: @%s (id=%s)", me.username, me.id)

    try:
        await bot.delete_webhook(drop_pending_updates=True)
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await bot.session.close()


def run() -> None:
    while True:
        try:
            asyncio.run(main())
        except KeyboardInterrupt:
            logger.info("Stopped by user")
            break
        except Exception as exc:  # noqa: BLE001
            logger.exception("Bot crashed, restarting in 5s: %s", exc)
            import time
            time.sleep(5)


if __name__ == "__main__":
    run()
