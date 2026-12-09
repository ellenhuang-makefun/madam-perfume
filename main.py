import os

ENTRY_PARTS = [
    "Madam Moiselle-inspired, 15ml alcohol; drops B ",
    "patchouli4 white-musk3 vanilla2 opoponax1 tonka1 vetiver1; ",
    "H Turkish-rose4 mimosa2 jasmine3 ylang-ylang2; ",
    "T bergamot-FCF3 orange2 orange-blossom1 mandarin1. ",
    "Stir B-H-T, seal dark 6wk, roll weekly, filter. ",
    "Patch-test; flammable.",
]


def entry_text():
    return "".join(ENTRY_PARTS) + "\n"


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    text = entry_text()
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
