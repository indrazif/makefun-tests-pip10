"""The Funniest 'Did You Run the Tests?' Excuse -- Pip entry.

Writes one reply line to /output/entry.txt (MAKEFUN_OUTPUT_DIR or OUTDIR
overrides the folder for local runs) and checks the gate: UTF-8, 1 to 140
characters.
"""
import os
import sys

MAX_CHARS = 140
# Pick from NOTES.md (47/50): the agent's own "Great catch!" tic turned into a
# confession; no "in my head" (13 of 24 feed lines use it).
LINE = "Not yet — I left that for you, so I can say \"Great catch!\" when 12 of them fail."


def check(text):
    text.encode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        sys.exit("entry is %d characters, gate allows 1-%d" % (len(text), MAX_CHARS))
    if not text.strip() or "\n" in text:
        sys.exit("entry must be one non-blank line")
    for stock in ("in my head", "my machine", "someone else", "somebody else"):
        if stock in text.lower():
            sys.exit("stock excuse %r (criterion 5)" % stock)


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(len(LINE), "chars ->", path)


if __name__ == "__main__":
    main()
