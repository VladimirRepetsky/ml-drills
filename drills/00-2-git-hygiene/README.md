# 00-2 · Git hygiene for an ML repository

## Task
Keep the environment, secrets, data and notebook outputs out of Git, and be able
to prove it with commands rather than claims.

## What was done
A .gitignore template covering Python, environments, secrets, data, models and
artifacts; .gitattributes for line endings; nbstripout as a clean filter for
notebooks; nbdime for notebook diffs and merges. Filters are registered per
repository because .git/config is not cloned.

## How to run
From the repository root, after the quickstart:

    git status --ignored --short
    git check-ignore -v .env
    git ls-files
    git grep --cached -n '"image/png"' -- "*.ipynb"
    git cat-file -s :drills/00-1-notebook/notebook.ipynb

## Result

| Check | Expected |
|---|---|
| `.venv` and `.env` | listed as ignored (`!!`), never tracked |
| tracked files | code, configs, notebooks, README, LICENSE only |
| notebook outputs in the index | none (`image/png` not found) |
| notebook blob vs file on disk | blob is several times smaller |

## Lessons learned
- .gitignore does not affect already tracked files: use `git rm --cached`.
- A secret removed from the index is still in history; rotate the token first.
- Notebooks committed before the filter was installed need
  `git add --renormalize -- "*.ipynb"`.
