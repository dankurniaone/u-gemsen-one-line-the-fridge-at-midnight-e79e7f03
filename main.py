import os
from pathlib import Path

LINE = (
    "I opened the fridge at 12:14 for water, then lost a ten-minute "
    "custody battle over the last dumpling to tomorrow-me, who had "
    "lunch plans and one devastating argument: 'You already had today.'"
)


def main():
    for target in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"):
        if not target:
            continue
        try:
            out = Path(target)
            out.mkdir(parents=True, exist_ok=True)
            (out / "entry.txt").write_text(LINE, encoding="utf-8")
        except Exception:
            pass


if __name__ == "__main__":
    main()
