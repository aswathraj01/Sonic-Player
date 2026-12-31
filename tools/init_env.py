"""Create a local Flutter environment file without overwriting an existing one."""

import os
from pathlib import Path
import sys


def initialize(root: Path) -> int:
    template = root / ".env.example"
    target = root / ".env"
    if target.exists() or target.is_symlink():
        print(".env already exists; left unchanged.")
        return 0

    try:
        content = template.read_bytes()
    except OSError:
        print("Cannot read .env.example; restore the template first.", file=sys.stderr)
        return 1

    try:
        fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        print(".env already exists; left unchanged.")
        return 0
    except OSError:
        print("Could not create .env; check directory permissions.", file=sys.stderr)
        return 1

    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(content)
    except OSError:
        print("Could not finish writing .env; inspect the file before retrying.",
              file=sys.stderr)
        return 1

    print("Created .env from .env.example. Supply your own restricted client configuration.")
    return 0


if __name__ == "__main__":
    sys.exit(initialize(Path(__file__).resolve().parent.parent))
