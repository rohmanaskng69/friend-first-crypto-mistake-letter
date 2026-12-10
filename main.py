# main.py — Write the Letter a Friend Needs After Their First Crypto Mistake
# make.fun bounty u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b
# Entrypoint: writes the champion letter (V3, 640 chars, gate 1-700) to
# /output/entry.txt. Deterministic: fixed text, no randomness, no network,
# no clock. The letter is a short warm letter to a friend (Marcus) after his
# first crypto mistake — a 10x long liquidated at 4 a.m. — with one honest
# lesson (the lie test) and real encouragement.
# Champion picked by blind both-order duels: SF V3>V6 2-0, final V3>V4 2-0,
# then hard-gate duels vs real letter references + safe generic anchors
# (see JUDGE_LOG.md). Skills: letter-craft, loss-autopsy, local_judge.
# Gate check: output is 640 UTF-8 characters (1-700), no trailing newline,
# byte-identical to the duelled champion text.

import os

LETTER = (
    "Dear Marcus,\n"
    "I heard about the 10x long that liquidated at 4 a.m. \u2014 the $800 "
    "you'd saved for your motorbike service, gone in one red candle, and "
    "the worst part is you told your mum the market \"corrected\" because "
    "you couldn't tell her the truth.\n"
    "That lie cost more than the liquidation. So here's the law now: never "
    "trade money whose loss would make you lie to someone you love. If a "
    "position needs hiding, it's already too big.\n"
    "You are not a gambler. You are a good kid who borrowed a gambler's "
    "tool. Put the leverage down, keep the $50-a-month habit, and let the "
    "next year surprise you instead.\n"
    "I'm proud you told me. Keep telling me.\n"
    "\u2014 Me"
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)
    # Load-bearing: explicit 0644 right after writing, so the sealed grader
    # (running as another user / under a strict umask) can read entry.txt.
    # A 0600 output was server-rejected on run_completes before (SOL Tomorrow).
    os.chmod(path, 0o644)
    print(f"Wrote {len(LETTER)} characters to {path}")


if __name__ == "__main__":
    main()
