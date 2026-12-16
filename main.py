import os

ENTRY = "it's 3am, the cake is gone, there's frosting on your shirt, and we both know it wasn't the cat."


def main():
    assert 1 <= len(ENTRY) <= 160
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
