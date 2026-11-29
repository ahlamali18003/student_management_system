"""Student Management System desktop application launcher."""

from pathlib import Path
import subprocess
import sys


BASE_DIR = Path(__file__).resolve().parent
LOGIN_SCRIPT = BASE_DIR / "login.py"


def main() -> int:
    """Start the login window as a separate process.

    ``login.py`` owns its Tkinter event loop and launches the dashboard after
    successful authentication. Importing it here would create the window as a
    side effect and then leave ``main.py`` trying to reuse destroyed widgets.
    """
    if not LOGIN_SCRIPT.is_file():
        print(f"Login script not found: {LOGIN_SCRIPT}", file=sys.stderr)
        return 1

    try:
        return subprocess.call([sys.executable, str(LOGIN_SCRIPT)], cwd=BASE_DIR)
    except OSError as error:
        print(f"Could not start the login window: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
