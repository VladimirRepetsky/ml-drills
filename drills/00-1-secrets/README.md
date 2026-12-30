# 00-1 · secrets hygiene

## Task
Read a key from a local .env file and never print or commit the value.

## What was done
The script loads .env with python-dotenv, reads DUMMY_API_KEY and prints a mask
with the length only. If the key is missing it exits with a clear message instead
of failing silently. .env is gitignored; .env.example ships with an EMPTY value.

## How to run
From the repository root:

    Copy-Item .env.example .env
    # then open .env and set DUMMY_API_KEY to any training value
    uv run python drills/00-1-secrets/secrets_demo.py

On Linux/macOS use `cp .env.example .env`.

## Result
Output is `DUMMY_API_KEY: *** (length 15)`. Copying the example alone is not
enough: the value must be filled in, otherwise the script exits with a message.
A real token in this program lives outside all repositories.
