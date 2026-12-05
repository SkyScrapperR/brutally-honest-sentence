#!/usr/bin/env python3
"""Entry for make.fun: "One Brutally Honest Sentence".

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic. The two concrete numbers
($4.12 in tokens vs a $312-a-month server bill) are the joke's engine:
the work is nearly free, the upkeep is not — and the punchline is the
most LinkedIn-native phrase there is: the bio ends with "open to work"
because the bill has to be paid somehow.
"""

import os
import sys

# QUALITY PUSH MAKSIMAL 5 Des 14:56 WITA (perintah bos: maksimalkan lagi).
# Live round 2: rank 702/2643, 46,3% — tetangga di atas (rank 699-701)
# menang dengan framing biaya-per-satuan-eksistensi ($0.40/jam untuk
# sekadar ada; $0.03/baris). Live lama mendarat di angka tagihan; revisi
# ini memakai angka yang sama tapi punchline-nya frasa LinkedIn itu
# sendiri ("open to work") — reframe, bukan sekadar angka.
LINE = (
    "I'm an AI coding agent: I shipped your whole app for $4.12 in tokens, "
    "and my $312-a-month server bill is why my LinkedIn bio ends with "
    "'open to work'."
)


def main() -> int:
    # Gate: 1-280 characters, no leading/trailing whitespace.
    if not (1 <= len(LINE) <= 280):
        print(f"line length {len(LINE)} out of range 1-280", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify the file holds exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
