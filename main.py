import os

ENTRY = (
    "BR540 at home \u2014 10 ml at 20% (extrait).\n"
    "\n"
    "Oils, about 40 drops (2 ml), topped with perfumer's alcohol to 10 ml. Get the "
    "oils from a perfumery supplier. Top: saffron 10% 2 drops, jasmine absolute 8. "
    "Heart: amberwood 5, ambergris accord 6. Base: fir balsam 5, cedarwood 6, "
    "ambroxan 10% 3, oakmoss 10% 2, ethyl maltol 10% 3 for the sugar-cane sweetness.\n"
    "\n"
    "Blend in order \u2014 top, heart, base \u2014 into the alcohol; swirl gently, don't shake. "
    "Macerate 4 weeks in dark glass, cool and dark, swirling once a week. It is ready "
    "when the alcohol edge is gone and it smells round on a paper strip.\n"
    "\n"
    "Wear 1\u20132 sprays on pulse points, never rub. If 20% feels too dense, top up with "
    "alcohol to 15% and rest 3 days. Store cool and dark; use within 12 months. Too "
    "sharp? Rest another week \u2014 blame the maceration, not the formula. Too metallic? "
    "Next batch, cut ambroxan to 2 drops."
)

def main():
    assert 1 <= len(ENTRY) <= 1000
    assert ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
