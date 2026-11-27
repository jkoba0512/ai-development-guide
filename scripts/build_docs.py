"""Build English first, then Japanese under site/ja."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent

for config in ("mkdocs.yml", "mkdocs.ja.yml"):
    subprocess.run(
        [sys.executable, "-m", "mkdocs", "build", "--strict", "-f", config],
        cwd=ROOT,
        check=True,
    )
print("OK: English and Japanese built in site/ and site/ja/")
