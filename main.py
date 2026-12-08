"""Best AI Shorts Formula v4 entry builder.

Bounty: u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703
Gate: /output/entry.txt, UTF-8, 1-280 characters.
Writes the entry text to OUTPUT_PATH (env override) or /output/entry.txt.
"""

import os

# Hook lock (0-2s): exact frame, spoken first line, open loop.
HOOK = "0-2 POVphone6:00alarm,wallet+$47;'I slept,AI farmed,1fail+$?'"

# Caption system: 1 word at a time, font/weight/size, colour + stroke,
# numeric placement, highlight rule with its reason.
CAPTION = "C1w MontserratXB72wht/blk4px@62%;$/time yel=proof+srch"

# Retention map: second-by-second beats, two named re-hooks,
# balance-now payoff, tomorrow question, loopback to the 6am frame.
BEATS = [
    "2-8 2:00claim",
    "8-14 3:30swapfee rehook",
    "14-20 5:00stake",
    "20-25 rehookfail",
    "25-30 $now+tmrwQ>6am",
]
RETENTION = ";".join(BEATS)

# Tool chain with exact, rerunnable settings.
TOOLS = "T:Kling1080x1920/30fps,11Labs1.05x,CapCut autocap,cut<2s,-14LUFS"

# Series lock carried across episodes.
SERIES = "S:failQ"

ENTRY = HOOK + CAPTION + ";" + RETENTION + ";" + TOOLS + ";" + SERIES


def validate(text):
    n_chars = len(text)
    n_bytes = len(text.encode("utf-8"))
    assert 1 <= n_chars <= 280, f"entry length {n_chars} outside 1-280 gate"
    assert n_bytes == n_chars, "entry must stay plain ASCII (bytes == chars)"
    return n_chars


def main():
    text = ENTRY
    validate(text)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
