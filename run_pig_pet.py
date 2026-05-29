from __future__ import annotations

import argparse
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from pig_pet.app import create_window  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke-test", action="store_true")
    args = parser.parse_args(argv)

    window = create_window(ROOT / "assets" / "pig_pet")
    if args.smoke_test:
        window.root.update_idletasks()
        window.root.destroy()
        return 0

    window.run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
