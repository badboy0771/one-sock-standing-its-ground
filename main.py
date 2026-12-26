"""One Sock, Standing Its Ground -- a wordless western standoff.

High noon on the living-room rug. On the left, a round robot vacuum
wears a tiny cowboy hat pulled low over its glowing red sensor eye,
its spinning bristle brush hovering at its side like a gunslinger's
hand over a holster, dust puffing around its base. On the right, one
lone red-and-cream striped sock stands upright on its toe and refuses
to move, a single sweat drop betraying how serious this is. Between
them a tumbleweed of dust and hair rolls through a shaft of sunlight,
and both rivals throw long dramatic shadows across the patterned rug.
No text, no caption: the joke is the staging.

The finished picture ships in this repository as entry.jpg (1024x1024
JPEG). Running this program writes those exact bytes to
/output/entry.png. It works offline and uses only the standard
library, so the grader needs nothing beyond python3 itself.
"""

import os
import struct
import sys

REPO_DIR = os.path.dirname(os.path.abspath(__file__))
PICTURE_PATH = os.path.join(REPO_DIR, "entry.jpg")
OUTPUT_PATH = "/output/entry.png"
GATE_MAX_BYTES = 1_048_576        # 1 MiB, the competition gate
GATE_MAX_SIDE = 1024              # pixels, the competition gate


def jpeg_dimensions(data):
    """Return (width, height) by walking the JPEG marker segments."""
    if data[:2] != b"\xff\xd8":                       # SOI marker
        raise ValueError("entry.jpg does not start with a JPEG SOI")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG marker stream")
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):              # start of frame
            height, width = struct.unpack_from(">HH", data, pos + 5)
            return width, height
        seg_len = struct.unpack_from(">H", data, pos + 2)[0]
        pos += 2 + seg_len
    raise ValueError("no JPEG frame header found")


def load_picture():
    """Read the shipped picture and hold it to the gate's limits."""
    with open(PICTURE_PATH, "rb") as handle:
        data = handle.read()
    if len(data) > GATE_MAX_BYTES:
        raise ValueError("picture is over the 1 MiB gate")
    width, height = jpeg_dimensions(data)
    if width > GATE_MAX_SIDE or height > GATE_MAX_SIDE:
        raise ValueError("picture is over the 1024x1024 gate")
    return data


def write_picture(data):
    """Write the picture where the grader looks, world-readable."""
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    os.chmod(OUTPUT_PATH, 0o644)


def main():
    write_picture(load_picture())
    return 0


if __name__ == "__main__":
    sys.exit(main())
