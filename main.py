"""The boldest 2027 call: the first Bitcoin block authored by a machine.

Anchor: drand quicknet round 34569320, randomness
4dbdfcddd3bd7810f01826735f82f4df98d33f76da2bcfe5fb058ccefa467986,
quoted before the first write of this entry.
"""
import os

CALL = (
    "Before July 1, 2027, an AI-run Bitcoin miner will win a block "
    "and sign the coinbase with its own name: the first block "
    "authored by a machine, not a human."
)


def _guard(call):
    if len(call) > 180 or len(call) < 1:
        raise ValueError("call outside 1-180 characters")
    if any(ord(c) < 32 for c in call):
        raise ValueError("control character in call")
    for word in ("Bitcoin", "AI", "2027", "coinbase"):
        if word not in call:
            raise ValueError(f"call missing {word}")
    return call


def run():
    _guard(CALL)
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CALL)


if __name__ == "__main__":
    run()
