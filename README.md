# Product Catalog Automation with Python

Python automation project that turns a folder of product images into a structured Excel catalog.

## The problem

Managing a catalog with thousands of images was time-consuming because product codes, prices, and categories were embedded in folder names and filenames. Creating an Excel catalog manually would be slow and error-prone.

## The solution

This script scans image folders and extracts:

- Category from the parent folder
- Product code or name from the filename
- Price in Costa Rican colones from the filename
- Original local image path

It then generates a clean Excel workbook ready for review or further processing.

## Results

- Processes thousands of product images automatically
- Produces a structured Excel catalog
- Reduces manual data entry
- Handles filenames whose price includes periods or commas

## Technologies

Python, pandas, openpyxl, file-system automation, Excel, AI-assisted development.

## Privacy

The source images and the generated commercial catalog are intentionally excluded from this repository. This project contains only reusable code and documentation.

## Run locally

```bash
pip install -r requirements.txt
python src/catalog_builder.py "C:\\path\\to\\product-images" --output catalog.xlsx
```

## Example filename

`LS-029 ¢600.jpg` becomes:

| Category | Product | Price |
| --- | --- | ---: |
| Lipsticks | LS-029 | 600 |

