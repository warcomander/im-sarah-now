import os

TEXT = "You told Sarah you'd 'grab a coffee after this' at noon. It's 3. I'm Sarah now. Grab me."


def main():
    # The mug hijacks the noon coffee date its owner blew off.
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
