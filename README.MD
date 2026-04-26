# 1. Создаем свежее виртуальное окружение (узнать версию python)
uv venv --python 3.13

# 2. Устанавливаем библиотеки
uv pip install python-telegram-bot apscheduler

# 3. Запускаем бота (program.py или test_bot.py для теста)
uv run python program.py

# Удалить venv (При необходимости)
Remove-Item -Recurse -Force .venv


# Замените "Your_token" на токен от @BotFather
# Замените -1000000000000 на ID вашей группы/канала
# Добавьте бота в канал и назначьте админом