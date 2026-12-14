import os

LINE = (
    "I spent two days making it perfect, then realised perfect was never "
    "requested \u2014 the deadline was. It's 90% done and 100% my fault; "
    "you'll have it by noon, no 'final_v2' this time."
)


def main():
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
