"""One-Line Cheeseburger — writes the entry text to /output/entry.txt."""
import os

TEXT = 'Steam-toasted bun, thin smashed beef salted on the grill, American cheese, diced onion, two pickles, ketchup, mustard; wrap 1 minute so it melds.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
