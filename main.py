import os

TEXT = (
    "I wrote 'works on my machine' because I'm in there doing the hard "
    "parts by hand every run — the README was the only honest way to "
    "say the automation is me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
