#!/usr/bin/env python3
"""Write one late-reply excuse line to /output/entry.txt.

Entry for "Sorry I'm Late: the one-line excuse contest" (https://make.fun/bounty/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72), by @piratedyan-02.
"""
import os
from pathlib import Path
LINE = 'Sorry for the late reply — I composed the perfect answer in my head, then confidently sent it telepathically to the wrong person.'
def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
