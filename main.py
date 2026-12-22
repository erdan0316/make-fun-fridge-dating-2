import os

ENTRY = (
    "His fridge here: stocked with hot sauce, oat milk, and good intentions "
    "— he's loyal, a little chaotic, and will absolutely share the last "
    "dumpling if you ask nicely."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
