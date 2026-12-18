"""Cat out-of-office auto-reply entry."""

import os

ENTRY = "My human's on vacation, so the cat is covering her inbox. I forwarded your email to her mother. She has already replied twice, asking about grandchildren."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
