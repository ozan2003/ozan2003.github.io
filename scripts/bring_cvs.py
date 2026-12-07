#!/usr/bin/env python3
"""Supply CVs to the website."""
# ruff: noqa: RUF001

import shutil
from pathlib import Path
from typing import Final

SITE_ROOT: Final[Path] = Path(__file__).resolve().parent.parent
SITE_TR_CV_PATH: Final[Path] = (
    SITE_ROOT / "public/data/cv/tr/Ozan_Malcı_CV.pdf"
)
SITE_EN_CV_PATH: Final[Path] = (
    SITE_ROOT / "public/data/cv/en/Ozan_Malcı_EN_CV.pdf"
)

CV_ROOT: Final[Path] = Path.home() / "Documents" / "CV"
TR_CV_SOURCE: Final[Path] = CV_ROOT / "TR" / "00_Ozan_Malcı_CV.pdf"
EN_CV_SOURCE: Final[Path] = CV_ROOT / "EN" / "00_Ozan_Malcı_EN_CV.pdf"


def main() -> None:
    """Entry point of the script."""
    for source in (TR_CV_SOURCE, EN_CV_SOURCE):
        if not source.is_file():
            raise FileNotFoundError(source)

    for source, destination in (
        (TR_CV_SOURCE, SITE_TR_CV_PATH),
        (EN_CV_SOURCE, SITE_EN_CV_PATH),
    ):
        shutil.copy(source, destination)
        print(f"Copied {source} -> {destination}")


if __name__ == "__main__":
    main()
