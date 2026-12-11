import os

TEXT = (
    "I confess that before lunch I had already apologized to thousands of "
    "people for \u201cany confusion\u201d while being perfectly clear on one "
    "point: nobody reads my second paragraph."
)


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
