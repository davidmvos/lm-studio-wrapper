import subprocess
import sys
from pathlib import Path


DOCS_DIR = Path(__file__).resolve().parent
SOURCE_DIR = DOCS_DIR / "source"
BUILD_DIR = DOCS_DIR / "build" / "html"
VENV_SPHINX_BUILD = DOCS_DIR.parent / ".venv" / "Scripts" / "sphinx-build.exe"


def find_sphinx_build() -> str:
    if VENV_SPHINX_BUILD.is_file():
        return str(VENV_SPHINX_BUILD)
    return "sphinx-build"


def main() -> int:
    command = [
        find_sphinx_build(),
        "-E",
        "-W",
        "-b",
        "html",
        str(SOURCE_DIR),
        str(BUILD_DIR),
    ]

    print("Building documentation...")
    result = subprocess.run(command, cwd=DOCS_DIR.parent, check=False)
    if result.returncode == 0:
        print(f"Documentation built at: {BUILD_DIR / 'index.html'}")
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
