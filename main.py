"""Write the fridge light's one line to /output/entry.txt."""

import os

LINE = (
    "3 a.m.: I'm lighting him drink leftover gravy from the jug, "
    "mumbling 'it's just cold soup' — blame his brother at "
    "breakfast; he invented that excuse."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
