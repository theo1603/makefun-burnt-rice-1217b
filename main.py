import os

TEXT = (
    "1. Off the heat, lift lid away and don't stir—stirring drags char and "
    "smoke through clean rice. "
    "2. Spoon pale shallow layers into a clean bowl, stopping at first golden "
    "grains; never scrape crust. "
    "3. Cover with damp towel 5 minutes to lift burnt smell, fluff gently, "
    "serve warm."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
