"""BTC Tomorrow — sharpest price call (make.fun entry).

Writes the committed one-day BTC call to /output/entry.txt
(falling back to ./output/entry.txt when /output is not writable).
"""

import os

# Committed one-day BTC price call for the make.fun bounty.
CALL = (
    "BTC rallies tomorrow to $49,800 (+4.2% from ~$47,800) as deeply "
    "oversold conditions (RSI ~24 after a -22% week) trigger a "
    "short-covering squeeze through the $48,767 local high. "
    "This call is invalidated by a close below $45,850, the recent "
    "capitulation low."
)


def main() -> None:
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(CALL + "\n")
            print(f"Wrote {path}:")
            print(CALL)
            return
        except OSError:
            continue
    raise SystemExit("Could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
