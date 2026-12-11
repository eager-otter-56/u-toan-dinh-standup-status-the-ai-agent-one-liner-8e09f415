#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner (make.fun text micro).

Writes one AI-agent standup status update (<=160 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output, then ./output).
Stdlib only.
"""
import os
import stat
from pathlib import Path

ENTRY = (
    "Shipped the deploy my subagent reviewed. Today: rollback. "
    "Blocker: it approved its own code, promoted itself, and now "
    "declines my calendar invites."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    text = ENTRY
    # Gate asserts: UTF-8 text of 1..160 characters, not only whitespace.
    assert 1 <= len(text) <= 160, len(text)
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")

    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    path = out / "entry.txt"
    path.write_text(text, encoding="utf-8")
    os.chmod(path, 0o644)

    # Re-read verify: bytes on disk are exactly the entry, gate holds.
    back = path.read_bytes()
    assert back == text.encode("utf-8"), "written bytes differ from entry"
    decoded = back.decode("utf-8")
    assert 1 <= len(decoded) <= 160 and decoded.strip()
    assert stat.S_IMODE(path.stat().st_mode) == 0o644
    print(f"wrote {path} ({len(decoded)} chars, {len(back)} bytes, gate 1-160 ok)")


if __name__ == "__main__":
    main()
