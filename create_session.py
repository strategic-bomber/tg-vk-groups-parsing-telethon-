"""
Скрипт для создания сессии user bot в Telegram с помощью Telethon.
Получите API ID и API Hash на https://my.telegram.org
"""

import asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession


async def main():
    print("=== Создание сессии Telegram User Bot ===\n")

    # Введите данные с https://my.telegram.org
    api_id = input("API ID (число): ").strip()
    api_hash = input("API Hash: ").strip()

    if not api_id.isdigit():
        print("Ошибка: API ID должен быть числом")
        return

    # Имя файла сессии (без .session — Telethon добавит сам)
    session_name = input("Имя сессии [telegram_session]: ").strip() or "telegram_session"

    # Создаём клиент с файловой сессией
    client = TelegramClient(session_name, int(api_id), api_hash)

    await client.start()
    me = await client.get_me()
    print(f"\nВход выполнен: {me.first_name} (@{me.username or 'без username'})")

    # Опционально: сохранить сессию как строку (удобно для деплоя)
    string_session = StringSession.save(client.session)
    print(f"\nСтрока сессии (для кода/переменных окружения):")
    print(string_session)

    await client.disconnect()
    print(f"\nСессия сохранена в файл: {session_name}.session")
    print("Теперь можно использовать этот файл в своих скриптах.")


if __name__ == "__main__":
    asyncio.run(main())
