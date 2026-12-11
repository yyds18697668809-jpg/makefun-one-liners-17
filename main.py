import os

ENTRY = "Sorry I'm late \u2014 I arrived at 8:47 and spent 40 minutes in the car park rehearsing this exact apology."

def main():
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 120
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
