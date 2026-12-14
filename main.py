"""Write the one-line late excuse to /output/entry.txt."""

import os

# The joke: the reminder sounded so authoritative that obeying it felt
# optional — as if the calendar had personally escorted me out the door.
LINE = (
    "Sorry I'm late — my calendar said 'leave now' so confidently "
    "that I assumed it had already handled the leaving part."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
