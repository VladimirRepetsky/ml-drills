# 00-1 · notebook that survives a restart

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/VladimirRepetsky/ml-drills/blob/main/drills/00-1-notebook/notebook.ipynb)

> Colab runs its own package versions. The reference pins for this repository
> live in uv.lock. Use the badge for a quick look, not for reproducing results.

## Task
Make a notebook that runs top to bottom after a full kernel restart, and keep its
outputs out of Git.

## What was done
The notebook prints versions, generates synthetic data with a fixed seed, shows
summary statistics and saves a plot. Outputs are stripped from Git by nbstripout,
so the result is published here instead of inside the notebook.

## How to run
From the repository root: `uv sync --frozen`, then open
`drills/00-1-notebook/notebook.ipynb`, select the `.venv` kernel and run
Restart & Run All.

## Result

![Distribution of generated values](assets/smoke_hist.png)

Protocol: 1000 samples from `numpy.random.default_rng(42).normal(loc=10, scale=2)`.
Run All passes in VS Code. The notebook looks empty on GitHub because outputs are
stripped - that is expected. In Colab, run Run All to produce them.
