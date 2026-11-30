# -*- coding: utf-8 -*-
"""Front-page launcher for the 29 November 2026 news image.

The finished page lives in this folder as base64 text (entry.png.b64).
This launcher turns that stored text back into the PNG file the judges
open: it decodes the payload and drops it into the output folder as
entry.png.

Nothing here touches the network, the clock, or any random source, and
the only file it ever writes is that one PNG, so repeated runs always
produce the same bytes.
"""

import base64
import os
import sys
from pathlib import Path


def script_folder():
    """Folder holding this launcher."""
    return Path(__file__).resolve().parent


def locate_payload():
    """Return the path of the base64 payload, or stop with an explanation."""
    beside_script = script_folder() / "entry.png.b64"
    if beside_script.is_file():
        return beside_script
    in_working_dir = Path.cwd() / "entry.png.b64"
    if in_working_dir.is_file():
        return in_working_dir
    raise SystemExit(
        "cannot find entry.png.b64: looked next to main.py (%s) and in the "
        "working directory (%s)" % (beside_script, in_working_dir)
    )


def pick_output_folder():
    """Decide where entry.png goes: argument, then OUTPUT_DIR, then /output."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    from_env = os.environ.get("OUTPUT_DIR")
    if from_env:
        return Path(from_env)
    return Path("/output")


def emit_front_page():
    """Decode the stored payload and write it out as entry.png."""
    payload_path = locate_payload()
    encoded_text = payload_path.read_bytes()
    image_bytes = base64.b64decode(encoded_text)
    destination = pick_output_folder()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.png"
    target.write_bytes(image_bytes)
    print("front page written to %s (%d bytes)" % (target, len(image_bytes)))


if __name__ == "__main__":
    emit_front_page()
