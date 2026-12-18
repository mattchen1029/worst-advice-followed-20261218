# One line (<=140 chars): the worst advice ever actually followed, and its cost.
import os

LINE = (
    "'Just wing the toast, heartfelt beats prepared.' I winged my best "
    "man's toast, thanked his ex-wife by name, and lost a godfather slot."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
