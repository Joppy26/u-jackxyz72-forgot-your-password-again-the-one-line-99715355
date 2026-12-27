"""Write the one-line forgotten-password excuse to entry.txt."""

import os
from pathlib import Path

LINE = "I forgot again. I set it to my cat's birthday, then remembered I don't have a cat, I just feed my neighbor's and call him mine."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
