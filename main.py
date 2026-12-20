"""World's Worst Guard Dog: The Snack Heist.

Copies the pre-rendered wordless comedy image beside this file to the
output directory the grader expects. Standard library only: the grader
sandbox has no Pillow, so nothing here renders or decodes the picture.
"""

import hashlib
import os
import struct
import sys

EXPECTED_SHA256 = "d591d4dc6b30d52d1999b0c34e3204e68e8e73aae44642b1fee688d6a4472754"
IMAGE_NAME = "entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024


def check_png(payload):
    """Gate self-check: whole PNG header, size cap, dimension cap."""
    if len(payload) > MAX_BYTES:
        raise SystemExit("entry.png over the 1 MiB gate cap")
    if not payload.startswith(PNG_SIGNATURE):
        raise SystemExit("entry.png is not a PNG")
    if payload[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", payload[16:24])
    if width > MAX_SIDE or height > MAX_SIDE or width == 0 or height == 0:
        raise SystemExit("entry.png dimensions outside the gate")
    return width, height


def output_directory():
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if from_env:
        return from_env
    return "/output"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    with open(source, "rb") as handle:
        payload = handle.read()
    digest = hashlib.sha256(payload).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit("entry.png checksum mismatch: " + digest)
    width, height = check_png(payload)
    target_dir = output_directory()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, IMAGE_NAME)
    staging = target + ".part"
    with open(staging, "wb") as handle:
        handle.write(payload)
    os.replace(staging, target)
    with open(target, "rb") as handle:
        written = handle.read()
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("written entry.png failed read-back verification")
    print("wrote", target, len(payload), "bytes", width, "x", height, digest)


if __name__ == "__main__":
    main()
