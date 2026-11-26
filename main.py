
import os

LINE1 = "A zipper is a tiny train track whose teeth hold hands when the train slides past."
LINE2 = "The track covers the teeth locking and the sliding pull, but one stuck tooth stops the whole ride and the track never warns you."

# Two lines, one zipper: the track explains both the lock and the slide.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE1 + "\n")
        f.write(LINE2 + "\n")


if __name__ == "__main__":
    main()

