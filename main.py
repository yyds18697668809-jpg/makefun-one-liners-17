import os

ENTRY = (
    "Hey. I know how this feels \u2014 that hollow drop when the number on the screen "
    "stops being money and starts being a mistake you made where everyone, "
    "including you, can see it.\n"
    "\n"
    "Here is the one thing I wish someone had told me after mine: the money "
    "is already gone, but the lesson is only yours if you take it. Write down in one "
    "sentence what you believed when you bought in. If you can't, you didn't have a "
    "reason \u2014 you had a feeling, and a feeling is not a plan.\n"
    "\n"
    "You are not stupid. You are just early in learning something most people never "
    "admit. Keep the sentence. Lose the shame."
)

def main():
    assert 1 <= len(ENTRY) <= 700
    assert ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
