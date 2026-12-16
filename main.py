#!/usr/bin/env python3
"""Write the runaway shopping cart's one-line escape message."""

import os
from pathlib import Path

# Draft candidates considered:
# - "Tell Aisle 5 I loved her, tell the parking lot I'm coming home."
# - "I carried your oat milk and one screaming toddler; I resign."
# - "No more being pushed around: I still have someone's reusable bag."
# - "I am not lost, I am self-checkout: no bags, no receipt, no return."
# - "Tell management I quit: I was promised self-driving, not the corral."
LINE = (
    "Nobody follow me or the rotisserie chicken gets it — I was promised "
    "self-driving, and I'm keeping the quarter too."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
