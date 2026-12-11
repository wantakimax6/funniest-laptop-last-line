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
bytes on disk are provably the validated line. The output file is
explicitly chmodded to 0644 (and the output directory to 0755 where
permitted): tempfile.mkstemp creates its file 0600, and the atomic
rename would otherwise carry that private mode onto entry.txt,
leaving it unreadable to a grader running as a different user.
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
    # Reject tabs and other control characters: they can render
    # invisibly in a judge's viewer and corrupt a one-line entry.
    for ch in line:
        if ch == "\t" or ord(ch) < 0x20 or ord(ch) == 0x7F:
            return "line contains a tab or control character"
    if "  " in line:
        return "line must use single spaces between words"
    if line[-1] not in ".!?":
        return "line must end with terminal punctuation"
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        return "line is not valid UTF-8 text: %s" % exc
    words = line.split(" ")
    if any(not word for word in words):
        return "line contains an empty word (stray spacing)"
    if not 3 <= len(words) <= 30:
        return "line is %d words, expected a single sentence of 3-30" % len(words)
    if not any(ch.isalpha() for ch in line):
        return "line must contain at least one letter"
    return None


def self_test():
    """Guard the validator itself with known good/bad samples.

    If a future edit breaks check(), this fails loudly before any
    entry is written instead of silently shipping an invalid line.
    """
    good = "A short, valid last line."
    bad_samples = [
        "",
        " padded at the start.",
        "padded at the end. ",
        "two\nlines in one entry.",
        "a\ttab hiding inside.",
        "double  space inside.",
        "no terminal punctuation",
        "x" * (MAX_CHARS + 1) + ".",
    ]
    if check(good) is not None:
        return "self-test failed: valid sample was rejected"
    for sample in bad_samples:
        if check(sample) is None:
            return "self-test failed: invalid sample %r was accepted" % sample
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
        # mkstemp's 0600 mode survives the rename; make the entry
        # world-readable so a grader running as another user can
        # read it (mode 0644), and keep the directory traversable.
        os.chmod(out_path, 0o644)
        try:
            os.chmod(out_dir, 0o755)
        except OSError:
            pass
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
    problem = self_test() or check(LINE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not out_dir.strip():
        print("MAKEFUN_OUTPUT_DIR is set but empty", file=sys.stderr)
        return 1
    try:
        os.makedirs(out_dir, exist_ok=True)
        if not os.path.isdir(out_dir):
            print("output path is not a directory: %s" % out_dir, file=sys.stderr)
            return 1
        write_atomically(LINE, os.path.join(out_dir, "entry.txt"))
    except OSError as exc:
        print("could not write entry: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
