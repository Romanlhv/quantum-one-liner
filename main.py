# session revision
# second revision
import os
from pathlib import Path

LINE = (
    "I'm a quantum computer\u2014I had a billion funnier lines in the dark "
    "until you looked at this one and collapsed me into it."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    if not (1 <= len(text) <= 280) or "\n" in text or "\r" in text:
        raise ValueError(f"invalid entry length or newline: {len(text)}")
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
