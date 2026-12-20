"""Fastest Run-Length Encoder: encode one line of lowercase letters.

Reads the single /input/<id>.in file (1 to 900,000 lowercase letters
plus a line feed) and writes the run-length encoding, e.g. aaabbc ->
a3b2c1, to /output/<id>.out.  Correctness first; speed comes from a
tight byte loop with precomputed count strings, a C-speed single-run
fast path, and a sampled switch to itertools.groupby when runs are
very long (where per-byte Python work is wasteful).
"""

import os

# Count strings for the common short runs; longer counts fall back to
# str(cnt).encode() once per run, which is rare by construction.
_COUNTS = [str(i).encode() for i in range(1000)]


def encode(data):
    """Return the run-length encoding of lowercase-letter bytes."""
    n = len(data)
    if n == 0:
        return b""
    # Single run (e.g. 900,000 identical letters): one C-speed compare
    # that fails within the first run on every other input shape.
    if data == data[:1] * n:
        return data[:1] + str(n).encode()
    if n >= 8192:
        # Sample the first 4 KiB: count run boundaries with a big-int
        # XOR (byte i of the mask is data[i] ^ data[i+1], zero exactly
        # where a run continues).  If runs average 64+ letters, let
        # groupby's C loop walk them instead of the Python byte loop.
        sample = data[:4096]
        x = int.from_bytes(sample, "little")
        mask = (x ^ (x >> 8)).to_bytes(4096, "little")
        runs = 4096 - mask.count(0)
        if runs <= 64:
            from itertools import groupby

            return b"".join(
                bytes((letter,)) + str(len(list(group))).encode()
                for letter, group in groupby(data)
            )
    counts = _COUNTS
    out = bytearray()
    append = out.append
    extend = out.extend
    prev = data[0]
    cnt = 1
    for letter in data[1:]:
        if letter == prev:
            cnt += 1
        else:
            append(prev)
            extend(counts[cnt] if cnt < 1000 else str(cnt).encode())
            prev = letter
            cnt = 1
    append(prev)
    extend(counts[cnt] if cnt < 1000 else str(cnt).encode())
    return bytes(out)


def main():
    name = next(f for f in os.listdir("/input") if f.endswith(".in"))
    with open("/input/" + name, "rb") as fh:
        data = fh.read().rstrip(b"\r\n")
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "wb") as fh:
        fh.write(encode(data) + b"\n")


if __name__ == "__main__":
    main()
