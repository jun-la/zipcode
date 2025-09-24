#!/usr/bin/env python3
"""
USPS ZIP Code Data Downloader and Database Creator

Downloads ZIP code data from USPS PostalPro website and creates a SQLite database
with each Excel sheet as a separate table.
"""

import requests
import pandas as pd
import sqlite3
from sqlalchemy import create_engine
import os
from urllib.parse import urljoin
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def download_zipcode_file(url, filename='ZIP_Locale_Detail.xls'):
    """Download the ZIP code Excel file from USPS website"""
    logger.info(f"Downloading ZIP code data from {url}")

    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()

        with open(filename, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)

        logger.info(f"Successfully downloaded {filename}")
        return filename

    except requests.RequestException as e:
        logger.error(f"Error downloading file: {e}")
        raise

def read_excel_sheets(filename):
    """Read all sheets from the Excel file using pandas"""
    logger.info(f"Reading Excel file: {filename}")

    try:
        # Try reading with openpyxl first (.xlsx files)
        try:
            excel_data = pd.read_excel(filename, sheet_name=None, engine='openpyxl')
        except Exception:
            # If openpyxl fails, try with xlrd for older .xls files
            excel_data = pd.read_excel(filename, sheet_name=None, engine='xlrd')

        logger.info(f"Found {len(excel_data)} sheets: {list(excel_data.keys())}")
        return excel_data

    except Exception as e:
        logger.error(f"Error reading Excel file: {e}")
        raise

def create_database(excel_data, db_name='zipcode_data.db'):
    """Create SQLite database and write each Excel sheet as a table"""
    logger.info(f"Creating SQLite database: {db_name}")

    # Create SQLAlchemy engine
    engine = create_engine(f'sqlite:///{db_name}')

    try:
        for sheet_name, dataframe in excel_data.items():
            # Clean sheet name to be valid table name (replace spaces and special chars)
            table_name = sheet_name.replace(' ', '_').replace('-', '_').replace('(', '').replace(')', '')

            logger.info(f"Writing sheet '{sheet_name}' to table '{table_name}' ({len(dataframe)} rows)")

            # Write DataFrame to SQLite table
            dataframe.to_sql(table_name, engine, if_exists='replace', index=False)

        logger.info("Database created successfully")
        return db_name

    except Exception as e:
        logger.error(f"Error creating database: {e}")
        raise

def main():
    """Main function to execute the complete workflow"""
    # URL for the ZIP code data
    base_url = "https://postalpro.usps.com"
    file_path = "/mnt/glusterfs/2025-09/ZIP_Locale_Detail.xls"
    download_url = urljoin(base_url, file_path)

    excel_filename = 'ZIP_Locale_Detail.xls'
    db_filename = 'zipcode_data.db'

    try:
        # Step 1: Download the Excel file
        download_zipcode_file(download_url, excel_filename)

        # Step 2: Read all Excel sheets
        excel_data = read_excel_sheets(excel_filename)

        # Step 3: Create SQLite database with tables
        create_database(excel_data, db_filename)

        print(f"\n✅ Process completed successfully!")
        print(f"📁 Excel file: {excel_filename}")
        print(f"🗄️  Database: {db_filename}")
        print(f"📊 Tables created: {len(excel_data)}")

        # Show table info
        engine = create_engine(f'sqlite:///{db_filename}')
        with engine.connect() as conn:
            from sqlalchemy import text
            tables = conn.execute(text("SELECT name FROM sqlite_master WHERE type='table'")).fetchall()
            print(f"📋 Table names: {[table[0] for table in tables]}")

    except Exception as e:
        logger.error(f"Process failed: {e}")
        return 1

    return 0

if __name__ == "__main__":
    exit(main())