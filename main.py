import os

RECIPE = (
    "Sift bitter fines from 100g coarse coffee, sea-salt size; add 1000g 20C "
    "water (1:10) in jar. Stir 30 sec, cover, steep 14h. Paper-filter, "
    "never squeeze. Serve 1:1 with cold water."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
