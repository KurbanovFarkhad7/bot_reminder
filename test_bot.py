import asyncio
from telegram import Bot

API_TOKEN = "Your_token"
CHAT_ID = -1000000000000

async def test():
    bot = Bot(token=API_TOKEN)
    try:
        await bot.send_message(chat_id=CHAT_ID, text="Бот работает!")
        print("Сообщение отправлено!")
    except Exception as e:
        print(f"Ошибка: {e}")

asyncio.run(test())