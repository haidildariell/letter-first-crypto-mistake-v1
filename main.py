"""Write a short letter to a friend after their first crypto mistake."""

LINES = [
    "Hey. I heard about the midnight thing \u2014 deleting the app at 12:47 "
    "like quitting cigarettes, then reinstalling it over toast, thumb "
    "moving before you'd decided anything.",
    "I've done that dance. Mine was a Travelodge near Leicester, 2am, "
    "phone in the beige bin, down $163; by 7:15 I was outside Tesco with "
    "a meal deal, redownloading it on the pavement.",
    "What it taught me: deleting wasn't strength or weakness, it was a "
    "mood, and moods aren't decisions. The app never held the feeling. "
    "I carried it.",
    "You survived its worst hour. So tonight, phone on the far "
    "side of the room. Write one sentence in a notebook on what that "
    "number means now \u2014 then text it to me tomorrow. I'll be awake.",
]

LETTER = " ".join(LINES)


def write_letter(directory):
    import os

    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LETTER)


def main():
    try:
        write_letter("/output")
    except OSError:
        write_letter("output")


if __name__ == "__main__":
    main()
