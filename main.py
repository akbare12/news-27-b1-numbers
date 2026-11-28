"""Entry point for the news-image-20261127 front page (account b1, Trio A).

The image itself is rendered at build time by gen.py (Pillow) and shipped in
this repository as entry.png; the grader runs with the standard library only,
so this program must not import Pillow, numpy, or anything beyond the stdlib.
All it does is copy the shipped image into the output directory the grader
provides, exactly once, with a world-readable file mode, and nothing else.
"""
import os
import shutil

# The output directory is chosen by the grader through the environment; when
# it is absent (a local run) we fall back to a plain "out" directory next to
# the working directory, which keeps local checks identical to grading runs.
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "out"
ENTRY_NAME = "entry.png"

# The shipped image lives beside this file in the repository, so the copy
# source never depends on the current working directory the grader starts in.
REPO_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(REPO_DIR, ENTRY_NAME)


def output_path():
    """Return the full destination path for the entry image."""
    out_dir = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    return os.path.join(out_dir, ENTRY_NAME)


def ensure_output_dir(path):
    """Create the destination directory if it does not exist yet."""
    out_dir = os.path.dirname(path)
    if out_dir and not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)


def copy_entry():
    """Copy the shipped entry.png to the grader output directory.

    shutil.copyfile is used deliberately: it writes the destination with a
    normal readable mode and never touches the output directory's own mode,
    so the grader (which may run as another user) can always read the file.
    No temporary file, no rename, no chmod of any directory is involved here.
    """
    dest = output_path()
    ensure_output_dir(dest)
    if not os.path.isfile(SOURCE_PATH):
        raise FileNotFoundError("shipped entry image not found: " + SOURCE_PATH)
    shutil.copyfile(SOURCE_PATH, dest)
    # Only the destination file itself gets its mode set; the output folder
    # and its parents are left exactly as the grader created them, because
    # changing their mode from an unprivileged grader user fails the run.
    # The file mode is set explicitly so the copy is readable (0644) even
    # when the surrounding environment starts from a restrictive umask.
    os.chmod(dest, 0o644)
    return dest


def verify_copy(dest):
    """Check the copy is a complete PNG with the same size as the source."""
    src_size = os.path.getsize(SOURCE_PATH)
    dst_size = os.path.getsize(dest)
    if src_size != dst_size:
        raise ValueError("copy size mismatch: source %d bytes, dest %d bytes"
                         % (src_size, dst_size))
    with open(dest, "rb") as fh:
        header = fh.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        raise ValueError("destination is not a PNG file: " + dest)
    return dst_size


def main():
    # The copy is deterministic: the same shipped bytes land in the output
    # on every run, so the grader's two runs always write identical bytes.
    dest = copy_entry()
    size = verify_copy(dest)
    print("entry written to %s (%d bytes)" % (dest, size))


if __name__ == "__main__":
    main()
