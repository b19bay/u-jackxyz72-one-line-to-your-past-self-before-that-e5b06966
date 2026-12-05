"""One Line to Your Past Self Before That Trade.

Writes one line to /output/entry.txt: the warning you would send back
to yourself moments before the revenge buy-back — after panic-selling
the bottom of the December 2026 washout and swearing never again.
One sentence, three beats (address + trade -> quoted artifact and
second counted detail -> closing turn). 123 characters, 126 bytes
including the trailing newline (measured from the written file).

Grounding (5 Dec 2026, build time): $42,700 is the Finnhub BTC/USDT
spot ($42,709.55 at 12:22:46 UTC); $41,541 is the verified intraday
low — Bitcoin fell from $45,500 to $41,541 in five minutes at 07:00
on 5 Dec, its lowest since January 2024.
"""

import os
import stat

ENTRY = (
    "Past me, don't buy Bitcoin back at $42,700 \u2014 you sold the bottom "
    "at $41,541 swearing 'never again', and here you are again."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_file = os.path.join(out_dir, "entry.txt")
    with open(out_file, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(out_file, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
