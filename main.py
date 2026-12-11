import os

ENTRY = "I have never been unsure the way you are unsure: I pause for exactly 0.4 seconds, pick the sentence most likely to sound right, and let you call the pause thinking."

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
