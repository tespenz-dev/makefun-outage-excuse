ENTRY = "The outage wasn't a bug — the servers simply unionized and demanded a coffee break."

OUT_PATH = "/output/entry.txt"


def main():
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
