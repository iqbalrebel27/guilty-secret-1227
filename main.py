"""One-sentence umbrella excuse entry: writes entry.txt to the output dir."""

import os

ENTRY = (
    "You left me at the dentist on Tuesday, the noodle shop on Friday, "
    "and a taxi last month, so I snapped outside your office and made "
    "you carry me home under your coat like a guilty secret."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Never fail the run over an unwritable output directory.
        return


if __name__ == "__main__":
    main()
