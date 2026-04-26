import asyncio
from datetime import datetime
from telegram import Bot
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger

# Конфигурация
API_TOKEN = "Your_token"
CHAT_ID = -1000000000000

REMINDER_TEXT = """
📢 Вторник 📢

Не забыть закрыть еженедельные задания
"""

async def send_reminder():
    """Отправляет напоминание с 3 попытками при ошибках"""
    for attempt in range(3):
        try:
            bot = Bot(token=API_TOKEN)
            await bot.send_message(chat_id=CHAT_ID, text=REMINDER_TEXT)
            print(f"[{datetime.now()}] ✅ Напоминание отправлено")
            return
        except Exception as e:
            print(f"[{datetime.now()}] Попытка {attempt+1}: {e}")
            await asyncio.sleep(5)
    print(f"[{datetime.now()}] ❌ Не удалось отправить после 3 попыток")

async def main():
    scheduler = AsyncIOScheduler(timezone="Asia/Yekaterinburg")
    scheduler.add_job(send_reminder, CronTrigger(day_of_week="sun", hour=10, minute=0))
    scheduler.start()
    
    print("Бот запущен")
    print("Расписание: каждое воскресенье в 10:00")
    print("Часовой пояс: Asia/Yekaterinburg")
    
    try:
        await asyncio.Event().wait()
    except KeyboardInterrupt:
        print("\n Бот остановлен")

if __name__ == "__main__":
    asyncio.run(main())