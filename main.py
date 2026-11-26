"""Entry program for the make.fun bounty news-image-20261126.

The artwork (entry.png, drawn from the verified stories of Thursday
26 November 2026) ships inside this repository.  The grader runs this
program in a fresh container with the repository mounted read-only and
a writable output directory; the program's whole job is to place the
artwork at <output dir>/entry.png, byte for byte, so two runs leave
exactly the same bytes.  Standard library only.

Deliberately minimal, mirroring the kit's starter: no directory walks,
no chmod of any directory, no environment variables beyond
MAKEFUN_OUTPUT_DIR.  Every step that can fail without losing the entry
is best-effort; the exit code is 1 only when the artwork cannot be
found or cannot be copied at all.
"""

import os
import shutil
import sys

ARTWORK = "entry.png"


def find_source():
    """Locate the artwork: beside this file, then cwd, then /bot."""
    candidates = []
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        candidates.append(os.path.join(here, ARTWORK))
    except Exception:
        pass
    candidates.append(os.path.join(os.getcwd(), ARTWORK))
    candidates.append(os.path.join("/bot", ARTWORK))
    for path in candidates:
        try:
            if os.path.isfile(path):
                return path
        except Exception:
            continue
    return None


def dest_dir():
    """MAKEFUN_OUTPUT_DIR when set and non-empty, else /output."""
    value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if value:
        return value
    return "/output"


def copy_artwork(src, dest):
    """Copy src to dest: manual byte copy first, shutil as fallback."""
    try:
        with open(src, "rb") as fh:
            data = fh.read()
        with open(dest, "wb") as fh:
            fh.write(data)
    except Exception:
        shutil.copyfile(src, dest)


def main():
    try:
        src = find_source()
        if src is None:
            print("entry.png: artwork not found", file=sys.stderr)
            return 1
        out_dir = dest_dir()
        try:
            os.makedirs(out_dir, exist_ok=True)
        except Exception:
            pass  # the grader pre-creates it; copying may still work
        dest = os.path.join(out_dir, ARTWORK)
        if os.path.abspath(dest) != os.path.abspath(src):
            copy_artwork(src, dest)
        try:
            os.chmod(dest, 0o644)
        except Exception:
            pass  # readability is best-effort, never fatal
        size = os.path.getsize(dest)
        if size != os.path.getsize(src):
            print("entry.png: size mismatch after copy", file=sys.stderr)
            return 1
        print("entry.png ready:", dest, size, "bytes")
        return 0
    except Exception as exc:  # copy failed: the only fatal path
        print("entry.png: copy failed:", exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
