"""Gold or Bitcoin: One Line, One Year Out.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
The line picks gold, grounded in live prices checked 6 Dec 2026 (WIB):
gold ~$3,795/oz holding steady while Bitcoin slid ~$10,000 to ~$43,000
in the 4-5 Dec crash (leverage unwinding, cryptography scare, forced selling).
"""

import os

LINE = (
    "Gold wins: Bitcoin lost $10,000 to $43,000 as gold held $3,795 "
    "\u2014 a store of value shouldn't need a margin call, "
    "though gold never doubles."
)


def main():
    # The gate refuses any entry over 140 characters, so check first.
    if len(LINE) > 140 or not LINE.strip():
        raise SystemExit("entry line must be 1-140 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
