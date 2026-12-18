#!/usr/bin/env python3
"""Night Shift Operator: Retro-Futuristic Mission Patch.

Validates the bundled entry-image.png against the competition gate
(whole PNG, at most 1 MiB, 1024x1024) and copies it to
/output/entry.png.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate_png(path):
    """Assert the file is a whole PNG within the gate limits."""
    size = os.path.getsize(path)
    assert 0 < size <= MAX_BYTES, f"entry image is {size} bytes, gate is {MAX_BYTES}"
    with open(path, "rb") as fh:
        data = fh.read()
    assert data[:8] == PNG_SIGNATURE, "missing PNG signature"
    # IHDR is the first chunk: 4-byte length, b'IHDR', then width/height.
    assert data[12:16] == b"IHDR", "first chunk is not IHDR"
    width, height = struct.unpack(">II", data[16:24])
    assert (width, height) == (EXPECTED_WIDTH, EXPECTED_HEIGHT), (
        f"entry image is {width}x{height}, expected "
        f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
    )
    # Walk every chunk so a truncated or padded file fails here, not
    # at the sealed gate: each chunk is length + type + data + CRC.
    offset = 8
    seen_iend = False
    while offset < len(data):
        assert offset + 12 <= len(data), "truncated PNG chunk header"
        (chunk_len,) = struct.unpack(">I", data[offset : offset + 4])
        chunk_type = data[offset + 4 : offset + 8]
        offset += 12 + chunk_len
        assert offset <= len(data), f"chunk {chunk_type!r} overruns file"
        if chunk_type == b"IEND":
            seen_iend = True
            break
    assert seen_iend, "missing IEND chunk; PNG is truncated"
    assert offset == len(data), "trailing bytes after IEND"
    return size, width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry-image.png")
    assert os.path.isfile(source), f"bundled asset not found: {source}"
    size, width, height = validate_png(source)
    os.makedirs("/output", exist_ok=True)
    destination = "/output/entry.png"
    shutil.copyfile(source, destination)
    # Re-validate what the judge will actually read.
    out_size, out_width, out_height = validate_png(destination)
    assert (out_size, out_width, out_height) == (size, width, height)
    print(f"wrote {destination}: {out_width}x{out_height}, {out_size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
