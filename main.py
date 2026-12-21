import os

ENTRY = (
    "I pushed your 214-page thesis off the desk because you cried over it "
    "all night while my bowl sat empty, and honestly, one of us had to "
    "finally let it go."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
