"""Write a cold brew concentrate recipe to /output/entry.txt."""

import os

RECIPE = (
    "100g coffee (coarse, sea-salt grind) + 650g cold filtered water. "
    "Stir 10s, steep 16h at 20C. Paper-filter, never squeeze. "
    "Dilute 1:2 over ice. Secret: 0.5g salt cuts bitterness."
)


def main() -> None:
    text = RECIPE + "\n"
    # Harness limit is 1-180 characters; count the trailing newline too.
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)
    print(RECIPE)


if __name__ == "__main__":
    main()
