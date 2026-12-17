import os

TEXT = "Logs Look Great (we stopped logging errors)"


def main():
    assert len(TEXT) <= 140
    assert len(TEXT.split(" (")[0].split()) == 3
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
