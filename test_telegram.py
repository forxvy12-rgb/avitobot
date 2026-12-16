import os
import json
import urllib.request

token = os.getenv("BOT_TOKEN")

if not token:
    raise SystemExit("BOT_TOKEN не найден")

url = f"https://api.telegram.org/bot{token}/getMe"

try:
    with urllib.request.urlopen(url, timeout=20) as response:
        data = json.load(response)
except Exception as error:
    raise SystemExit(f"Не удалось подключиться к Telegram: {type(error).__name__}")

if data.get("ok"):
    print("Ура! GitHub успешно подключился к Telegram!")
    print("Имя бота:", data["result"]["username"])
else:
    raise SystemExit("Telegram отклонил запрос. Проверь токен.")
