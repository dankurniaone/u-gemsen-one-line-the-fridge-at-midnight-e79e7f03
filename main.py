import os

LINE = (
    "At midnight I opened the fridge and respected my roommate's "
    "'DO NOT EAT' label on the noodles by eating only the noodles "
    "it wasn't physically touching."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
