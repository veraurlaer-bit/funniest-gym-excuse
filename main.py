# Entry program for a make.fun one-line contest.
LINE = "Skipping the gym today: my smartwatch says my resting heart rate is elite, and I refuse to ruin a personal best."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
