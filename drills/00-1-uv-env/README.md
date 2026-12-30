# 00-1 · uv environment

## Task
Prove that the environment is reproducible from a lock file.

## What was done
`uv init` plus `uv add` produced pyproject.toml and uv.lock. The venv was then
deleted and rebuilt with `uv sync`, giving identical library versions.

## How to run
From the repository root:

    uv sync --frozen
    uv run python drills/00-1-uv-env/versions.py

## Result
Versions are identical after a full rebuild. Exact pins, including transitive
dependencies, live in uv.lock. The generated versions.txt is a local report and
is intentionally not tracked.
