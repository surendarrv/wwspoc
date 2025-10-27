#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Read data from Sample JSON Upload.xlsx using openpyxl directly
"""

import json
import csv
from openpyxl import load_workbook

def read_excel_data():
    """Read data from Sample JSON Upload.xlsx using openpyxl"""
    
    excel_file = "Sample JSON Upload.xlsx"
    
    try:
        print("Reading Excel file: {}".format(excel_file))
        
        # Load workbook
        workbook = load_workbook(excel_file)
        
        # Get the first worksheet
        worksheet = workbook.active
        print("Worksheet name: {}".format(worksheet.title))
        
        # Get all data
        data = []
        headers = []
        
        # Read headers from first row
        for col in worksheet.iter_cols(min_row=1, max_row=1):
            headers.append(col[0].value)
        
        print("Columns found: {}".format(headers))
        
        # Read data rows
        for row in worksheet.iter_rows(min_row=2, values_only=True):
            if any(cell is not None for cell in row):  # Skip empty rows
                row_data = {}
                for i, value in enumerate(row):
                    if i < len(headers):
                        row_data[headers[i]] = value
                data.append(row_data)
        
        print("Number of data rows: {}".format(len(data)))
        
        # Display first few rows
        print("\nFirst few rows:")
        for i, row in enumerate(data[:3]):
            print("Row {}: {}".format(i+1, row))
        
        # Convert to CSV format for the API tester
        csv_file = "sample_data_from_excel.csv"
        
        # Create test data structure
        test_data = []
        
        for index, row_data in enumerate(data):
            # Try to identify the JSON request column
            json_request = None
            test_name = "Test {}".format(index + 1)
            
            # Look for columns that might contain JSON data
            for col_name, value in row_data.items():
                if col_name and ('json' in col_name.lower() or 'request' in col_name.lower() or 'data' in col_name.lower()):
                    json_request = value
                    break
            
            # If no JSON column found, use the first non-empty column or create a sample
            if json_request is None or json_request is None:
                # Use the first non-empty value or create a sample
                for col_name, value in row_data.items():
                    if value is not None and str(value).strip():
                        json_request = str(value)
                        break
                
                # If still no data, create a sample JSON request
                if json_request is None:
                    json_request = json.dumps({
                        "TradeId": "TRD{:03d}".format(index + 1),
                        "Symbol": "AAPL",
                        "Quantity": 100,
                        "Price": 150.50,
                        "Side": "Buy",
                        "TradeDate": "2024-01-01T10:30:00Z",
                        "AccountId": "ACC001"
                    })
            
            # Create test entry
            test_entry = {
                "test_name": test_name,
                "json_request": json_request,
                "expected_status": 200,
                "description": "Test from Excel row {}".format(index + 1)
            }
            
            test_data.append(test_entry)
        
        # Write to CSV
        with open(csv_file, "wb") as csvfile:
            fieldnames = ["test_name", "json_request", "expected_status", "description"]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            for row in test_data:
                writer.writerow(row)
        
        print("\nCSV file created: {}".format(csv_file))
        print("Number of test cases: {}".format(len(test_data)))
        
        return csv_file
        
    except Exception as e:
        print("Error reading Excel file: {}".format(str(e)))
        return None

if __name__ == "__main__":
    read_excel_data()
