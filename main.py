"""One Line Only: Your Cat's Honest Review of You.

Writes a single sentence -- the honest review a cat would give its
human -- to entry.txt in the output directory.

The output directory comes from MAKEFUN_OUTPUT_DIR and defaults to
/output. The file is created with mode 0644 and nothing here ever
touches the permissions of the output directory itself.
"""

import os
from pathlib import Path

LINE = (
    "Four stars: the kibble is punctual, but he locks the bathroom "
    "door like I haven't already supervised every shower."
)

OUTPUT_FILENAME = "entry.txt"
MAX_CHARS = 120


def main() -> None:
    line = LINE.strip()
    if not line or len(line) > MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_FILENAME
    fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, line.encode("utf-8"))
    finally:
        os.close(fd)
    # Pin the file's mode explicitly: os.open's mode is masked by the
    # caller's umask, so set it here. This touches only the file we
    # just wrote, never the output directory.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
