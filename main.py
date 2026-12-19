import os

LINE = (
    "Our rule: whoever finds the last 3 meatballs in the fridge at midnight "
    "wakes the other person to split them, so I ate 2 standing in the "
    "fridge light, then woke my brother at 12:09 to split the last one fair "
    "and square."
)


def write_entry():
    targets = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        targets.append(os.path.join(output_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(".", "output", "entry.txt"))

    for target in targets:
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except Exception:
            pass


if __name__ == "__main__":
    write_entry()
