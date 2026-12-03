import os

TEXT = "February 29, 2096: the world ends when a leap-day birthday kid turns 24, demands 96 years of back pay in cake, and the bakery's ovens unionize into a black hole."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
