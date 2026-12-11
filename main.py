import os

ENTRY = "My phone died at 1% mid-text; its final act was the low-battery warning \u2014 the closest it has ever come to saying I told you so."

def main():
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 140
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
