"""Write one short family scene to entry.txt for the make.fun judge."""

import os

TEXT = (
    "Dad's first braid leaned like a comma, so Mia wore it to school anyway "
    "and called it her thinking hairstyle. He practiced on her doll all week "
    "until it came out straight. She still asks for the crooked one."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
