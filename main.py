import os

TEXT = (
    "AI stocks beat Bitcoin over the next 12 months: Nvidia sells the shovels "
    "before anyone finds gold \u2014 Bitcoin is the gold-rush bet, AI stocks are "
    "the toll road every prospector pays."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
