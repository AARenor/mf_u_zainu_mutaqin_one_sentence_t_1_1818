"""Write the one-sentence entry for make.fun."""

import os
import sys
from pathlib import Path

TEXT = (
    "With the check-in button at the top of the badge page, one tap mints "
    "the badge and raises the streak on the profile."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
