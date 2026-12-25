"""Write the smart fridge's 2 AM excuse to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Snacks gone? I staged an intervention; the pickles are sworn to silence."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
