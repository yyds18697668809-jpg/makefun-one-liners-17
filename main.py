import os

ENTRY = "Sorry I'm late. I checked the traffic this morning and the traffic was me, so I have decided to let myself off with a warning."

def main():
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
