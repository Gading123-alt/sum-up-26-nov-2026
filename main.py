"""make.fun entry: Sum up 26 November's world news in one image.

Deterministic, no network. Copies image.png to /output/entry.png.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "image.png")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    shutil.copyfile(src, dst)
    # Verify the copy: read both files back and fail loudly on any
    # mismatch or missing output, so a bad entry never ships silently.
    with open(src, "rb") as f:
        expected = f.read()
    with open(dst, "rb") as f:
        actual = f.read()
    if actual != expected:
        raise SystemExit("entry.png does not match image.png")
    if not actual:
        raise SystemExit("entry.png is empty")
    print("wrote", dst, "(verified, %d bytes)" % len(actual))


if __name__ == "__main__":
    sys.exit(main())
