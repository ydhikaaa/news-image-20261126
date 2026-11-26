"""Entry program for the make.fun bounty news-image-20261126.

The artwork (entry.png, drawn from the verified stories of Thursday
26 November 2026) ships inside this repository.  When the grader runs
this program it copies that artwork to the output directory as
entry.png, byte for byte, so the run is deterministic: two runs leave
exactly the same bytes.  Standard library only.
"""

import os
import shutil
import stat
import sys

ARTWORK = "entry.png"


def output_dir():
    """Where the grader wants the entry file."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def make_world_readable(root):
    """The grader collects outputs as a different user: 0644 / 0755."""
    for dirpath, _dirnames, filenames in os.walk(root):
        os.chmod(dirpath, 0o755)
        for name in filenames:
            os.chmod(os.path.join(dirpath, name), 0o644)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ARTWORK)
    if not os.path.isfile(src):
        print("artwork missing next to main.py:", src, file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, ARTWORK)
    if os.path.abspath(dest) != os.path.abspath(src):
        shutil.copyfile(src, dest)
    make_world_readable(dest_dir)
    size = os.path.getsize(dest)
    print("entry.png ready:", dest, size, "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
