"""One-sentence umbrella excuse entry: writes entry.txt to the output dir."""

import os

ENTRY = (
    "Nine winters, one taped rib: I snapped in the downpour outside "
    "the pharmacy so you'd replace me, but you carried me home, taped "
    "me again, and told the cashier next morning I was \"basically new.\""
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
