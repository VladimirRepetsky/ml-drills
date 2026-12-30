"""secrets_demo.py - read a key from .env, print a mask only."""

import os

from dotenv import load_dotenv

loaded = load_dotenv()
print(".env loaded:", loaded)

key = os.getenv("DUMMY_API_KEY")
if not key:
    raise SystemExit("DUMMY_API_KEY is not set. Copy .env.example to .env and fill it in.")

print("DUMMY_API_KEY: *** (length", len(key), ")")
