import os

# A houseplant that has quietly given up, in one line.
# The succulent's estate planning is not encouraging.
LINE = (
    "Water me or don't; I've read the succulent's will "
    "and I've made my peace with the windowsill."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
