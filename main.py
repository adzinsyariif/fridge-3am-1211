"""One Image: The Fridge at 3 A.M.

Copies the bundled fridge-night image to /output/entry.png.
Only the standard library is used, and only /output/entry.png is written.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSET = HERE / "assets" / "fridge.png"
OUTPUT = Path("/output") / "entry.png"


def main() -> None:
    if not ASSET.is_file():
        raise FileNotFoundError(f"bundled image missing: {ASSET}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ASSET, OUTPUT)
    if OUTPUT.stat().st_size != ASSET.stat().st_size:
        raise IOError("copied image size mismatch")


if __name__ == "__main__":
    main()
