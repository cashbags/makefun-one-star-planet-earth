"""One-star review of Planet Earth: the time zones.

Writes one plain-text review to /output/entry.txt.
Deterministic: fixed text, no randomness, clock, network or input.
Verified: 3 local runs write byte-identical entry.txt, 126 bytes,
sha256 9eaa54cb4338a41c17e67919d68694f0a0a134229671d512c62bbf3fcb44f61b.
"""
import os

LINE = (
    "1 star. Flew east, lost a day; flew west, found it again, "
    "still tired. The planet sells 24 time zones and staffs "
    "none of them."
)


def main():
    assert 1 <= len(LINE) <= 159, len(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: fewer bytes wins ties


if __name__ == "__main__":
    main()
