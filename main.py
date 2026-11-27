"""Copy the pre-rendered front page into the grader output directory.

Stdlib only: the grader runs with no third-party packages installed, so
this module imports nothing but os and shutil. The image itself is
rendered at build time by gen.py (Pillow) and committed as entry.png.
"""
import os
import shutil


SRC_NAME = "entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SRC_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    # copyfile keeps the file world-readable; force 0644 so any
    # scorer user can read the output (a 0600 temp file would break it).
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
