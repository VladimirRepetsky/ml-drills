"""secrets_demo.py — читаем ключ из .env, печатаем только маску."""
import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
loaded = load_dotenv(ROOT / ".env")
print(".env загружен:", loaded)

key = os.getenv("DUMMY_API_KEY")
if not key:
    raise SystemExit("DUMMY_API_KEY не задан. Скопируй .env.example в .env и заполни.")

print("DUMMY_API_KEY: *** (длина", len(key), ")")