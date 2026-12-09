import os

LINE = (
    "Give every daily check-in a one-in-seven chance to mint a surprise "
    "limited badge that can only be completed by checking in again "
    "tomorrow, turning each visit into a reason to return and each "
    "streak into a collection worth finishing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
