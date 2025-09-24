# USPS ZIP Code Data Downloader

A Python tool that downloads US ZIP code data from the USPS PostalPro website and creates a SQLite database with organized tables.

## Features

- Downloads the latest ZIP code data from USPS PostalPro
- Supports both old (.xls) and new (.xlsx) Excel formats
- Creates SQLite database with each Excel sheet as a separate table
- Includes comprehensive logging and error handling
- Preserves original sheet names as table names

## Requirements

- Python 3.7+
- Virtual environment (recommended)

## Installation

1. Clone or download this project
2. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the main script:
```bash
python zipcode_downloader.py
```

The program will:
1. Download the ZIP code Excel file from USPS
2. Read all sheets from the Excel file
3. Create a SQLite database (`zipcode_data.db`)
4. Import each sheet as a separate table

## Output

- **Excel file**: `ZIP_Locale_Detail.xls` (downloaded from USPS)
- **Database**: `zipcode_data.db` (SQLite database)
- **Tables created**:
  - `ZIP_DETAIL` - Main ZIP code data (~44,000 records)
  - `Unique_ZIP_DETAIL` - Unique ZIP codes (~2,000 records)
  - `Other` - Additional ZIP code information (~1,500 records)

## Data Source

Data is downloaded from: https://postalpro.usps.com/ZIP_Locale_Detail

The dataset contains ZIP codes with associated Area and District Codes, updated monthly by USPS.

## Project Structure

```
zipcode/
├── zipcode_downloader.py  # Main script
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── .gitignore           # Git ignore rules
└── venv/                # Virtual environment (created after setup)
```

## Dependencies

- `pandas` - Excel file processing and data manipulation
- `requests` - HTTP requests for file download
- `sqlalchemy` - Database operations
- `openpyxl` - Excel (.xlsx) file support
- `xlrd` - Legacy Excel (.xls) file support

## License

This project is for educational and research purposes. The ZIP code data is provided by USPS.