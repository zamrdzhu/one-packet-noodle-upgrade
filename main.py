#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.
Stdlib only. Output goes to ``$OUTPUT_DIR/entry.txt`` (default
``/output``); a relative OUTPUT_DIR is resolved against this script's
directory.
"""

import os
from pathlib import Path

ENTRY = (
    # One sentence, 178 characters: the upgrade is blooming the dry
    # seasoning in brown butter — a real, tonight-doable restaurant trick.
    "Bloom the seasoning in foaming brown butter with crisped garlic "
    "and a pinch of sugar, then toss the noodles through it until every "
    "strand turns glossy, nutty and restaurant-rich."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    output_path = Path(output_dir)
    if not output_path.is_absolute():
        output_path = Path(__file__).resolve().parent / output_path
    output_path.mkdir(parents=True, exist_ok=True)
    (output_path / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
