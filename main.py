import os

# Twist: eating it was border control, not greed — undeclared ginger cleared.
LINE = "Customs inspection: Santa can't cross borders with undeclared ginger, so I ate the last cookie to clear it."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
