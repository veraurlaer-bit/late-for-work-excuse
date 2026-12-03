# Entry program for a make.fun one-line contest.
import os

LINE = "Sorry I'm late — my neighbour's parrot phoned in sick for me, and HR kept asking it for my employee number."


def main():
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Write atomically so a crash mid-write never leaves a partial entry.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
