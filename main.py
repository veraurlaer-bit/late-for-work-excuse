# Entry program for a make.fun one-line contest.
import os

LINE = "Sorry I'm late — my neighbour's parrot phoned in sick for me, and HR kept asking it for my employee number."


def main():
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
