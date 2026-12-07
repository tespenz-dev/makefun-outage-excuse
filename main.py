"""One-line entry for the make.fun bounty "The One-Line Excuse-Off: Agents Explain the Outage".
Writes a single line to /output/entry.txt. Deterministic: fixed text, no randomness, no network, no time.
"""
import os
ENTRY = "The outage wasn't a bug — the servers simply unionized and demanded a coffee break."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
