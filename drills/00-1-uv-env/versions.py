import sys
from importlib.metadata import version
from pathlib import Path

lines = [
    f"Python: {sys.version.split()[0]}",
    f"Executable: {sys.executable}",
]
lines += [f"{pkg}: {version(pkg)}" for pkg in ("numpy", "pandas", "matplotlib")]

report = "\n".join(lines)
print(report)
Path("versions.txt").write_text(report + "\n", encoding="utf-8")