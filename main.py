import os

# The houseplant review: written in the plant's own voice.
# Watering like a rumour covers both drought and flood.
# Rotating the pot toward a wall is the light complaint.
# Calling it good light is the caretaker's self-deception.
# One line, honest about neglect, under 199 characters.
# A performance review format makes the grievance formal.

LINE = (
    "Performance review: he waters me like a rumour, rarely and then far "
    "too much at once, rotates my pot toward a wall, and calls it good light."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
