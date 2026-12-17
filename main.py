import os

STEPS = (
    "1. Kill the heat and vent the lid away from your face; do not stir, "
    "or you will fold char and smoke through the clean rice.",
    "2. Spoon the pale top off in shallow layers into a clean, dry bowl, "
    "stopping the moment grains turn golden or smell scorched; leave "
    "the crust untouched in the pot.",
    "3. Cover the bowl with a damp towel for 5 minutes to pull off the "
    "burnt smell, then fluff once with a fork and serve warm.",
)

TEXT = " ".join(STEPS)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
