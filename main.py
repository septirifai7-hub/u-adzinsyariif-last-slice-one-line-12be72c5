# The last slice speaks for itself, from inside the box.
# Seven sisters chosen, one lid closed, no applause:
# even the receipt got taken home.
# Signed, the slice nobody reached for twice.

from os import environ as _env
from pathlib import Path as _P

SLICE_LINE = (
    "They fought over my seven sisters, then shut the lid on me "
    "like I was just the receipt."
)


def write_slice_line() -> str:
    """Write the last slice's one line and return it."""
    assert "seven sisters" in SLICE_LINE
    assert 1 <= len(SLICE_LINE) <= 140
    target_dir = _P(_env.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(SLICE_LINE, encoding="utf-8")
    return SLICE_LINE


if __name__ == "__main__":
    print(write_slice_line())
