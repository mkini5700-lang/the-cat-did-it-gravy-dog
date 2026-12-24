#!/usr/bin/env python3
"""Entry program: publish picture.jpg as the judged image.

The gate wants one whole PNG or JPEG, at most 1 MiB, at
/output/entry.png (ENTRY_OUTPUT overrides the path for local runs).
The picture ships beside this file; we validate it, then copy it
atomically so a partial file is never visible at the output path.
"""

import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "picture.jpg"
DEFAULT_OUTPUT = Path("/output/entry.png")
MAX_BYTES = 1_048_576  # 1 MiB gate limit
JPEG_MAGIC = b"\xff\xd8\xff"
JPEG_END = b"\xff\xd9"


def load_picture() -> bytes:
    data = PICTURE.read_bytes()
    if not data.startswith(JPEG_MAGIC) or not data.rstrip().endswith(JPEG_END):
        raise ValueError(f"{PICTURE.name} is not a whole JPEG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"{PICTURE.name} is {len(data)} bytes, over the 1 MiB gate")
    return data


def publish(data: bytes, output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=output.parent, prefix=".entry-", suffix=".tmp")
    tmp = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, output)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise


def main() -> int:
    output = Path(os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT)
    try:
        publish(load_picture(), output)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
