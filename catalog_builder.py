"""Build an Excel catalog from product-image filenames.

Expected filename format: <product name> ¢<price>.<image extension>
Example: LS-029 ¢600.jpg
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

import pandas as pd


IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
PRICE_PATTERN = re.compile(r"(?P<product>.*?)\s*¢\s*(?P<price>[0-9][0-9.,]*)\s*$")


def parse_price(value: str) -> float | int | None:
    """Convert Costa Rican price text such as 2.500 or 7.599,25 to a number."""
    if not value:
        return None

    normalized = value.replace(" ", "")
    if "." in normalized and "," in normalized:
        normalized = normalized.replace(".", "").replace(",", ".")
    elif "." in normalized:
        normalized = normalized.replace(".", "")
    elif "," in normalized:
        normalized = normalized.replace(",", "")

    number = float(normalized)
    return int(number) if number.is_integer() else number


def is_image_file(path: Path) -> bool:
    """Accept normal image extensions and images whose price looks like an extension."""
    if path.suffix.lower() in IMAGE_EXTENSIONS:
        return True

    try:
        header = path.read_bytes()[:12]
    except OSError:
        return False

    return (
        header.startswith(b"\xff\xd8\xff")  # JPEG
        or header.startswith(b"\x89PNG\r\n\x1a\n")  # PNG
        or (header.startswith(b"RIFF") and header[8:12] == b"WEBP")  # WebP
    )


def parse_filename(path: Path) -> dict[str, object]:
    """Extract product name and price without mistaking a price for an extension."""
    filename = path.name
    stem = path.stem if path.suffix.lower() in IMAGE_EXTENSIONS else filename
    match = PRICE_PATTERN.match(stem)

    product = match.group("product").strip() if match else stem.strip()
    price_number = parse_price(match.group("price")) if match else None

    return {
        "Category": path.parent.name,
        "Product": product,
        "Price_CRC": price_number,
        "Image_Path": str(path.resolve()),
    }


def build_catalog(images_root: Path, output_file: Path) -> int:
    files = [
        path
        for path in images_root.rglob("*")
        if path.is_file() and is_image_file(path)
    ]
    records = [parse_filename(path) for path in files]
    catalog = pd.DataFrame(records).sort_values(["Category", "Product"])
    catalog.to_excel(output_file, index=False)
    return len(catalog)


def main() -> None:
    parser = argparse.ArgumentParser(description="Create an Excel product catalog from image folders.")
    parser.add_argument("images_root", type=Path, help="Folder containing product images")
    parser.add_argument("--output", type=Path, default=Path("catalog.xlsx"), help="Output .xlsx file")
    args = parser.parse_args()

    count = build_catalog(args.images_root, args.output)
    print(f"Created {args.output} with {count} products.")


if __name__ == "__main__":
    main()
