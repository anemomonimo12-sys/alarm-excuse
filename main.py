import os

# alarm clock excuse, polished
LINE = "I did ring at 7, but you hit snooze with such conviction I assumed it was a hostage negotiation, so I stood down."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
