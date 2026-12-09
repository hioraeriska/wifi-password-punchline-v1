#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — entry program.

Writes one line of comedy about Wi-Fi passwords to entry.txt.
Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""
import os
from pathlib import Path

JOKE = "My router password is still admin after six years, so the neighbors stopped stealing Wi-Fi and started charging us rent."
# Single line, 120 chars: inside the 1-140 gate, no trailing explanation.

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")

if __name__ == "__main__":
    main()
