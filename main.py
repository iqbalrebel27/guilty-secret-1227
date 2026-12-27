"""One-sentence umbrella excuse entry: writes entry.txt to the output dir."""

import os

ENTRY = (
    "At 8:17 I snapped in the downpour, flipped inside out onto "
    "Mrs Delgado from 3A, and she is still pointing my bent rib at "
    "your soaked shoes as the 8:22 bus leaves without us."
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
