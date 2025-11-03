#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Web-based API Testing Application with UI
"""

from flask import Flask, render_template, request, jsonify, send_file
import json
import time
import os
import ssl
import urllib2
from datetime import datetime
from OpenSSL import crypto
import tempfile
import csv

app = Flask(__name__)

# Load configuration from config.json
def load_config():
    try:
        with open('config.json', 'r') as f:
            config_data = json.load(f)
        
        # Flatten the config for easier access
        current_config = {
            'base_url': config_data['api_config']['base_url'],
            'endpoint': config_data['api_config'].get('endpoint', '/v1/ExecutedTrades/CreateExecutedTrade'),
            'consumer_id': config_data['authentication']['consumer_id'],
            'firm_id': config_data['api_config']['headers']['Firmid'],
            'client_app_id': config_data['api_config']['headers'].get('client-app-id', 'e20e2a1e-384d-4c03-84dc-76d7967fbb5c'),
            'cert_file': config_data['authentication']['cert_file'],
            'key_file': config_data['authentication']['key_file'],
            'password_cert': config_data['authentication']['password_cert']
        }
        return current_config
    except Exception as e:
        print("Error loading config: {}".format(str(e)))
        # Fallback to default config
        return {
            'base_url': 'https://qa-apigateway.betasys.com',
            'endpoint': '/v1/ExecutedTrades/CreateExecutedTrade',
            'consumer_id': 'internaluse',
            'firm_id': '0002',
            'cert_file': 'certificate_new.pem',
            'key_file': 'private_key_no_password_new.pem',
            'password_cert': 'R3f1n1t1v$123'
        }

# Global variables for configuration
current_config = load_config()

# For Python 2.7 compatibility
try:
    import urllib2
    import ssl
    PYTHON3 = False
except ImportError:
    import urllib.request as urllib2
    import ssl
    PYTHON3 = True

def make_api_request(json_request, test_name, config):
    """Make API request with certificate authentication"""
    try:
        # Prepare URL
        url = config['base_url'] + config['endpoint']
        
        # Prepare headers
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Consumerid': config.get('consumer_id', 'internaluse'),
            'Firmid': config.get('firm_id', '0002'),
            'client-app-id': config.get('client_app_id', 'e20e2a1e-384d-4c03-84dc-76d7967fbb5c')
        }
        
        # Prepare request data
        try:
            # Clean up the JSON string first
            if isinstance(json_request, str):
                # Remove any extra whitespace and fix common issues
                json_request_clean = json_request.strip()
                # Parse JSON to validate it, but keep it as a string for sending
                parsed_json = json.loads(json_request_clean)
                # Use the original cleaned string, not the parsed object
                request_data = json_request_clean
            else:
                request_data = json_request
        except ValueError as e:
            return {
                'test_name': test_name,
                'status_code': 'ERROR',
                'response_time': 0,
                'response_body': 'Invalid JSON in request: {}. JSON was: {}'.format(str(e), json_request[:200] + '...' if len(json_request) > 200 else json_request),
                'success': False,
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'request_data': json_request
            }
        
        # Make the request
        start_time = time.time()
        
        # Create request - request_data is already a JSON string
        data = request_data
        
        # Debug: Print the JSON being sent
        print("JSON being sent to API:")
        print("=" * 50)
        print(data)
        print("=" * 50)
        print("JSON length: {} characters".format(len(data)))
        
        # Validate JSON before sending
        try:
            json.loads(data)
            print("JSON validation: VALID")
        except Exception as json_error:
            print("JSON validation: INVALID - {}".format(str(json_error)))
            print("Raw data type: {}".format(type(request_data)))
            print("Raw data: {}".format(repr(request_data)))
        
        # Ensure proper encoding
        if PYTHON3:
            data = data.encode('utf-8')
        
        req = urllib2.Request(url, data, headers)
        
        # Create SSL context for certificate authentication
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        # Load client certificate
        if os.path.exists(config['cert_file']) and os.path.exists(config['key_file']):
            ssl_context.load_cert_chain(config['cert_file'], config['key_file'], config['password_cert'])
        
        # Make the request with SSL context
        response = urllib2.urlopen(req, timeout=30, context=ssl_context)
        response_time = round((time.time() - start_time) * 1000, 2)
        
        # Get response data
        response_body = response.read()
        status_code = response.getcode()
        
        # Try to parse JSON response
        try:
            if PYTHON3:
                response_body = json.loads(response_body.decode('utf-8'))
            else:
                response_body = json.loads(response_body)
        except:
            if PYTHON3:
                response_body = response_body.decode('utf-8')
            else:
                response_body = str(response_body)
        
        return {
            'test_name': test_name,
            'status_code': status_code,
            'response_time': response_time,
            'response_body': response_body,
            'success': status_code == 200,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'request_data': request_data,
            'url': url
        }
        
    except urllib2.HTTPError as e:
        response_time = round((time.time() - start_time) * 1000, 2)
        
        # Get error response body
        try:
            error_body = e.read()
            if PYTHON3:
                error_body = error_body.decode('utf-8')
            else:
                error_body = error_body
            
            # Try to parse as JSON
            try:
                error_json = json.loads(error_body)
                error_body = error_json
            except:
                pass
        except:
            error_body = str(e)
        
        return {
            'test_name': test_name,
            'status_code': e.code,
            'response_time': response_time,
            'response_body': error_body,
            'success': False,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'request_data': request_data if 'request_data' in locals() else json_request
        }
        
    except Exception as e:
        response_time = round((time.time() - start_time) * 1000, 2)
        return {
            'test_name': test_name,
            'status_code': 'ERROR',
            'response_time': response_time,
            'response_body': 'Unexpected error: {}'.format(str(e)),
            'success': False,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'request_data': request_data if 'request_data' in locals() else json_request
        }

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and process Excel data"""
    print("=== UPLOAD REQUEST RECEIVED ===")
    print("Request method: {}".format(request.method))
    print("Request files: {}".format(request.files))
    print("Request form: {}".format(request.form))
    
    try:
        if 'file' not in request.files:
            print("ERROR: No file in request.files")
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        print("File object: {}".format(file))
        print("File filename: {}".format(file.filename))
        
        if file.filename == '':
            print("ERROR: Empty filename")
            return jsonify({'error': 'No file selected'}), 400
        
        # Debug: Print file info
        print("Uploaded file: {}".format(file.filename))
        print("File type: {}".format(file.content_type))
        
        # Process the uploaded Excel file directly
        if file:
            # Save uploaded file temporarily
            filename = file.filename
            file_path = os.path.join(tempfile.gettempdir(), filename)
            
            # Save file using a more reliable method
            try:
                # Reset file pointer to beginning
                file.seek(0)
                
                # Read the file content
                file_content = file.read()
                print("File content size: {} bytes".format(len(file_content)))
                
                # Write content to file
                with open(file_path, 'wb') as f:
                    f.write(file_content)
                
                # Verify file was saved correctly
                if os.path.exists(file_path):
                    file_size = os.path.getsize(file_path)
                    print("Saved uploaded file to: {}".format(file_path))
                    print("File size after saving: {} bytes".format(file_size))
                    
                    if file_size == 0:
                        return jsonify({'error': 'Uploaded file appears to be empty or corrupted'}), 400
                else:
                    return jsonify({'error': 'Failed to save uploaded file'}), 500
                    
            except Exception as e:
                print("Error saving file: {}".format(str(e)))
                return jsonify({'error': 'Error saving uploaded file: {}'.format(str(e))}), 500
            
            test_data = []
            
            # Method 1: Try openpyxl with different approaches
            try:
                from openpyxl import load_workbook
                print("Trying openpyxl to read uploaded Excel file...")
                
                # Try different openpyxl options
                workbook = None
                try:
                    workbook = load_workbook(file_path, read_only=True, data_only=True)
                    print("openpyxl read_only=True succeeded")
                except:
                    try:
                        workbook = load_workbook(file_path, read_only=False, data_only=True)
                        print("openpyxl read_only=False succeeded")
                    except:
                        workbook = load_workbook(file_path)
                        print("openpyxl default mode succeeded")
                
                worksheet = workbook.active
                
                # Get headers from first row
                headers = []
                for cell in worksheet[1]:
                    if cell.value:
                        headers.append(str(cell.value))
                
                print("Headers found: {}".format(headers))
                
                # Process data rows
                row_num = 2
                for row in worksheet.iter_rows(min_row=2, values_only=True):
                    if not any(row):  # Skip empty rows
                        continue
                    
                    # Look for JSON column
                    json_request = None
                    for i, header in enumerate(headers):
                        if 'json' in str(header).lower() and i < len(row):
                            json_request = str(row[i]) if row[i] is not None else None
                            break
                    
                    # If no JSON column found, use first column
                    if json_request is None and len(row) > 0:
                        json_request = str(row[0]) if row[0] is not None else None
                    
                    if json_request and json_request.strip():
                        # Clean up the JSON string
                        json_request_clean = json_request.strip()
                        
                        # Try to parse and re-serialize to ensure it's valid JSON
                        try:
                            parsed_json = json.loads(json_request_clean)
                            # Re-serialize to ensure proper formatting
                            json_request_fixed = json.dumps(parsed_json, ensure_ascii=False)
                            print("JSON validation successful for row {}".format(row_num - 1))
                        except Exception as json_error:
                            print("JSON validation failed for row {}: {}".format(row_num - 1, str(json_error)))
                            print("Original JSON string: {}".format(repr(json_request_clean)))
                            # If parsing fails, just use the original string
                            json_request_fixed = json_request_clean
                        
                        test_data.append({
                            'test_name': 'Test {}'.format(row_num - 1),
                            'json_request': json_request_fixed,
                            'row_number': row_num - 1
                        })
                    
                    row_num += 1
                
                workbook.close()
                print("openpyxl succeeded, found {} test cases".format(len(test_data)))
                
            except Exception as e:
                print("openpyxl failed: {}".format(str(e)))
                
                # Method 2: Try pandas as fallback
                try:
                    import pandas as pd
                    print("Trying pandas to read uploaded Excel file...")
                    
                    # Try different pandas engines
                    df = None
                    try:
                        df = pd.read_excel(file_path, engine='openpyxl')
                        print("pandas with openpyxl engine succeeded")
                    except:
                        try:
                            df = pd.read_excel(file_path, engine='xlrd')
                            print("pandas with xlrd engine succeeded")
                        except:
                            df = pd.read_excel(file_path)
                            print("pandas default engine succeeded")
                    
                    for index, row in df.iterrows():
                        # Look for JSON column
                        json_request = None
                        for col in df.columns:
                            if 'json' in str(col).lower():
                                json_request = str(row[col]) if pd.notna(row[col]) else None
                                break
                        
                        if json_request is None and len(df.columns) > 0:
                            json_request = str(row[df.columns[0]]) if pd.notna(row[df.columns[0]]) else None
                        
                        if json_request and json_request.strip():
                            # Clean up the JSON string
                            json_request_clean = str(json_request).strip()
                            
                            # Try to parse and re-serialize to ensure it's valid JSON
                            try:
                                parsed_json = json.loads(json_request_clean)
                                # Re-serialize to ensure proper formatting
                                json_request_fixed = json.dumps(parsed_json, ensure_ascii=False)
                                print("JSON validation successful for row {}".format(row_num - 1))
                            except Exception as json_error:
                                print("JSON validation failed for row {}: {}".format(row_num - 1, str(json_error)))
                                print("Original JSON string: {}".format(repr(json_request_clean)))
                                # If parsing fails, just use the original string
                                json_request_fixed = json_request_clean
                            
                            test_data.append({
                                'test_name': 'Test {}'.format(index + 1),
                                'json_request': json_request_fixed,
                                'row_number': index + 1
                            })
                    
                    print("pandas succeeded, found {} test cases".format(len(test_data)))
                    
                except Exception as e2:
                    print("pandas also failed: {}".format(str(e2)))
                    
                    # Method 3: Try xlrd as last resort
                    try:
                        import xlrd
                        print("Trying xlrd to read uploaded Excel file...")
                        workbook = xlrd.open_workbook(file_path)
                        worksheet = workbook.sheet_by_index(0)
                        
                        # Get headers
                        headers = [str(cell) for cell in worksheet.row_values(0)]
                        
                        # Process data
                        for row_num in range(1, worksheet.nrows):
                            row = worksheet.row_values(row_num)
                            
                            # Look for JSON column
                            json_request = None
                            for i, header in enumerate(headers):
                                if 'json' in str(header).lower() and i < len(row):
                                    json_request = str(row[i]) if row[i] else None
                                    break
                            
                            # If no JSON column found, use first column
                            if json_request is None and len(row) > 0:
                                json_request = str(row[0]) if row[0] else None
                            
                            if json_request and json_request.strip():
                                # Clean up the JSON string
                                json_request_clean = str(json_request).strip()
                                
                                # Try to parse and re-serialize to ensure it's valid JSON
                                try:
                                    parsed_json = json.loads(json_request_clean)
                                    # Re-serialize to ensure proper formatting
                                    json_request_fixed = json.dumps(parsed_json, ensure_ascii=False)
                                    print("JSON validation successful for row {}".format(index + 1))
                                except Exception as json_error:
                                    print("JSON validation failed for row {}: {}".format(index + 1, str(json_error)))
                                    print("Original JSON string: {}".format(repr(json_request_clean)))
                                    # If parsing fails, just use the original string
                                    json_request_fixed = json_request_clean
                                
                                test_data.append({
                                    'test_name': 'Test {}'.format(row_num),
                                    'json_request': json_request_fixed,
                                    'row_number': row_num
                                })
                        
                        print("xlrd succeeded, found {} test cases".format(len(test_data)))
                        
                    except Exception as e3:
                        print("xlrd also failed: {}".format(str(e3)))
                        # Clean up temp file on error
                        if os.path.exists(file_path):
                            os.remove(file_path)
                        return jsonify({'error': 'Could not read Excel file with any method. Tried openpyxl, pandas, and xlrd. Last error: {}'.format(str(e3))}), 500
            
            # Clean up temp file
            if os.path.exists(file_path):
                os.remove(file_path)
            
            if test_data:
                return jsonify({
                    'success': True,
                    'data': test_data,
                    'message': 'Excel file processed successfully. Found {} test cases.'.format(len(test_data))
                })
            else:
                return jsonify({'error': 'No valid data found in Excel file'}), 400
        
        else:
            return jsonify({'error': 'No file uploaded. Please select a file first.'}), 400
    
    except Exception as e:
        return jsonify({'error': 'Error processing file: {}'.format(str(e))}), 500

@app.route('/run_tests', methods=['POST'])
def run_tests():
    """Run API tests"""
    try:
        data = request.get_json()
        test_cases = data.get('test_cases', [])
        config = data.get('config', current_config)
        
        # Update global config
        current_config.update(config)
        
        results = []
        total_tests = len(test_cases)
        
        for index, test_case in enumerate(test_cases):
            test_name = test_case.get('test_name', 'Test {}'.format(index + 1))
            json_request = test_case.get('json_request', '')
            
            print("Running test {}/{}: {}".format(index + 1, total_tests, test_name))
            
            # Make API request
            result = make_api_request(json_request, test_name, current_config)
            results.append(result)
            
            # Wait between requests (2 seconds)
            if index < total_tests - 1:
                time.sleep(2)
        
        return jsonify({
            'success': True,
            'results': results,
            'summary': {
                'total_tests': len(results),
                'successful_tests': sum(1 for r in results if r['success']),
                'failed_tests': sum(1 for r in results if not r['success']),
                'success_rate': round((sum(1 for r in results if r['success']) / float(len(results))) * 100, 1) if results else 0
            }
        })
    
    except Exception as e:
        return jsonify({'error': 'Error running tests: {}'.format(str(e))}), 500

@app.route('/export_results', methods=['POST'])
def export_results():
    """Export test results to JSON file"""
    try:
        data = request.get_json()
        results = data.get('results', [])
        
        # Create temporary file
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.json')
        json.dump(results, temp_file, indent=2)
        temp_file.close()
        
        return send_file(temp_file.name, as_attachment=True, attachment_filename='test_results.json')
    
    except Exception as e:
        return jsonify({'error': 'Error exporting results: {}'.format(str(e))}), 500

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    if not os.path.exists('templates'):
        os.makedirs('templates')
    
    # Create static directory if it doesn't exist
    if not os.path.exists('static'):
        os.makedirs('static')
    
    app.run(debug=True, host='0.0.0.0', port=5000)
