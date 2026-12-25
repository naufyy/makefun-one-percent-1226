import os

ENTRY = (
    "At 1%, I die holding 47 open tabs, three unsent drafts, and one screenshot "
    "you swore you'd look at later. Later is cancelled."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
