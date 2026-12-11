import os

ENTRY = "My kettle refuses to boil before 7 a.m. now: it says I have nowhere to be, and the worst part is, it checked my calendar first."

def main():
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 240
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
