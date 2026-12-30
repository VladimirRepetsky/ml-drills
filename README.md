# ml-drills

Small, runnable drills from my Classic ML study program. Each drill is a folder
with its own README: task, what was done, how to run, result.

This is a monorepo on purpose: one uv project, one lock file, one history. Small
exercises do not deserve thirty separate repositories.

## Drills

| Drill | Topic | Result |
|---|---|---|
| [00-1-uv-env](drills/00-1-uv-env/) | reproducible environment | identical versions after a full rebuild |
| [00-1-notebook](drills/00-1-notebook/) | notebook survives restart | Run All passes, plot produced |
| [00-1-secrets](drills/00-1-secrets/) | secrets hygiene | key from .env, mask only in output |
| [00-2-git-hygiene](drills/00-2-git-hygiene/) | Git hygiene | no venv, env, data or outputs in Git |

More drills are added as the program progresses. Modules 00.1 and 00.2 are
complete; next is the engineering Python minimum.

## Quickstart

Requirements: Python 3.12 and uv (https://docs.astral.sh/uv/).

    git clone https://github.com/VladimirRepetsky/ml-drills.git
    cd ml-drills
    uv sync --frozen
    uv run python hello.py
    uv run nbstripout --install --attributes .gitattributes
    uv run nbdime config-git --enable
    uv run git-nbmergedriver config --enable
    git config --local merge.jupyternotebook.command "git-nbmergedriver merge %O %A %B %L %P"

`hello.py` prints the interpreter path and library versions. Filters and drivers
live in `.git/config`, which is not cloned - that is why the install commands are
part of the setup. The last line is needed because `config-git --enable` does not
always register the merge driver. Verify that
`git config --local --get merge.jupyternotebook.command` is not empty.

Optional secrets demo:

    Copy-Item .env.example .env
    # then open .env and set DUMMY_API_KEY to any training value
    uv run python drills/00-1-secrets/secrets_demo.py

Then open `drills/00-1-notebook/notebook.ipynb`, select the `.venv` kernel and run
Restart & Run All.

## Repository structure

    drills/                 one folder per drill, each with its own README
    src/ml_drills/          package stub created by uv init
    .github/                pull request template
    hello.py                minimal entry point used by the quickstart
    .env.example            template with EMPTY values
    pyproject.toml          declared dependencies
    uv.lock                 exact pinned versions
    .python-version         Python 3.12

## Notes

- Notebook outputs are stripped from Git by nbstripout, so notebooks look empty
  on GitHub. Results are published in each drill README instead.
- No datasets are stored here. Synthetic data is generated inside the notebooks.
- `versions.txt` is a generated report with an absolute path and is not tracked.

## License

Code: MIT - see [LICENSE](LICENSE).
Data: synthetic, generated in this repository.
