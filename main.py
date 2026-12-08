#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

The line: "Drop in a six-minute egg marinated overnight in soy, mirin and
garlic, its jammy yolk melting into the broth until the whole bowl tastes
slow-cooked."
Why it wins: one concrete, kitchen-tested upgrade — a soy-marinated ajitama
egg — that a chef recognises instantly and a food writer can taste: the
jammy yolk enriches the broth, the marinade adds savoury depth, and the
bowl reads as slow-cooked rather than instant. One sentence, inside the
1-180 character gate.
"""
import os
from pathlib import Path

LINE = "Drop in a six-minute egg marinated overnight in soy, mirin and garlic, its jammy yolk melting into the broth until the whole bowl tastes slow-cooked."


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, gate needs 1-180"
    assert text.isascii(), "entry must be ASCII only"
    assert text.count(".") == 1 and text.endswith("."), "entry must be exactly one sentence"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == text, "round-trip mismatch"
    assert len(written.encode("utf-8")) == len(text), "non-ASCII slipped in"
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
