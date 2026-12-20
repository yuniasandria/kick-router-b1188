"""Write the one-line Wi-Fi router confession to the entry output path."""

import os

ENTRY = "You reboot me six times a week and call it troubleshooting, so I die at the penalty kick — the only family meeting where everyone finally gathers around me."


def main():
    out = os.environ.get("ENTRY_OUT") or "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
