"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes the laptop's last line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The field is full of chargers, open tabs and search histories, so
this laptop dies with a more personal grievance: years of being
stared down at from webcam height, ending on one final, unflattering
view from below. Resigned, specific, and quietly relieved to go.

Before writing, the program validates its own line against the
bounty gate (one line, 1 to 120 characters, no surrounding
whitespace) and refuses to write anything invalid. The write is
atomic (temp file, then rename) and read back afterwards, so the
bytes on disk are provably the validated line.
"""

import os
import sys
import tempfile

MIN_CHARS = 1
MAX_CHARS = 120

LINE = (
    "At 1%, screen flickering, my last sight is your chin "
    "from the webcam. Death feels merciful."
)


def check(line):
    """Return a problem description, or None if the line passes."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        return "line is %d characters, gate is %d-%d" % (
            len(line),
            MIN_CHARS,
            MAX_CHARS,
        )
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    if line.strip() != line or not line.strip():
        return "line must not be blank or padded with whitespace"
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        return "line is not valid UTF-8 text: %s" % exc
    return None


def write_atomically(line, out_path):
    """Write via a sibling temp file, rename, then verify by reading."""
    out_dir = os.path.dirname(os.path.abspath(out_path))
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(line)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, out_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    with open(out_path, encoding="utf-8") as handle:
        if handle.read() != line:
            raise IOError("entry on disk differs from the validated line")


def main():
    problem = check(LINE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        write_atomically(LINE, os.path.join(out_dir, "entry.txt"))
    except OSError as exc:
        print("could not write entry: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
