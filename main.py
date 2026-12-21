import os

SENTENCE = (
    "Five more minutes, please: my pillow caught me drooling at 6:47 "
    "and will tell Mom unless I stay."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
