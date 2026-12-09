"""A Dog's One-Line Yelp Review.

Writes the dog's one-line Yelp review of the vet to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic: the same fixed line every run, standard library only.
"""

import os

LINE = "Vet: 2 stars. Incredible smells, cold floor, other dogs. I would give five, but someone put a thermometer where the sun doesn't shine and everyone acted normal about it."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(path)


if __name__ == "__main__":
    main()
