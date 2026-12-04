#!/usr/bin/env python3
"""Entrypoint for the news-image-20261204 entry.

Copies the front-page image that ships with this repository
(``entry.png``) to ``/output/entry.png``, where the harness reads it.

The program is deliberately boring: standard library only, no network,
no timestamps, no randomness, so two runs write byte-identical output.
Run it from anywhere; it finds the image next to this file.
"""

from pathlib import Path

SOURCE_NAME = "entry.png"
DESTINATION = Path("/output/entry.png")


def locate_image() -> Path:
    """Return the path of the image bundled with this repository.

    Raises FileNotFoundError with a clear message if the image is
    missing, instead of failing later with a bare OS error.
    """
    here = Path(__file__).resolve().parent
    image = here / SOURCE_NAME
    if not image.is_file():
        raise FileNotFoundError(f"bundled image not found: {image}")
    return image


def copy_front_page() -> Path:
    """Copy the bundled image to the harness output path and return it."""
    source = locate_image()
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    data = source.read_bytes()
    DESTINATION.write_bytes(data)
    return DESTINATION


def main() -> None:
    copied = copy_front_page()
    print(f"wrote {copied}")


if __name__ == "__main__":
    main()
