import os

ENTRY = 'data was taken, result felt too confident, and temp was already lying, so data2 became the name we whisper when the code outlives its author.'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
