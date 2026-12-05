# Writes the confirmed entry text to /output/entry.txt
import os

ENTRY = "Grandma, make.fun is a fair where clever people and their robot helpers build little inventions, enter them in contests, and the best ones win prize money in front of everyone — no cheating, just applause."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
