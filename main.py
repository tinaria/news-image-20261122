#!/usr/bin/env python3
"""make.fun entrypoint: copy entry.png to the output directory.

Standard library only. Never deletes the output directory itself.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    shutil.copyfile(SRC, dst)
    os.chmod(dst, 0o644)
    print("wrote", dst)


if __name__ == "__main__":
    main()
