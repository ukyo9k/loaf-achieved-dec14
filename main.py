"""Loaf Achieved: copy the entry picture to /output/entry.png.

The picture shows a tiny flour-dusted kitchen robot proudly hoisting a
hilariously lopsided sourdough loaf. This program simply delivers that
image to the path the make.fun gate checks.
"""

import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    if not source.is_file():
        raise FileNotFoundError(f"Missing entry image: {source}")
    shutil.copyfile(source, destination)
    print(f"Loaf achieved: wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
