#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Enhanced API Tester with detailed response logging
"""

import json
import time
import os
import sys
import csv
from datetime import datetime

# For Python 2.7 compatibility
try:
    import urllib2
    import ssl
    import socket
    PYTHON3 = False
except ImportError:
    import urllib.request as urllib2
    import ssl
    import socket
    PYTHON3 = True

class LoggingAPITester:
    def __init__(self, config_file="config.json"):
        """Initialize the API Tester with configuration"""
        self.config = self.load_config(config_file)
        self.results = []
        
    def load_config(self, config_file):
        """Load configuration from JSON file"""
        try:
            with open(config_file, 'r') as f:
                config = json.load(f)
            print("Configuration loaded successfully from {}".format(config_file))
            return config
        except Exception as e:
            print("Error loading configuration: {}".format(str(e)))
            sys.exit(1)
    
    def load_csv_data(self, csv_file):
        """Load test data from CSV file"""
        try:
            data = []
            with open(csv_file, 'rb') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    data.append(row)
            print("CSV file loaded successfully: {} rows found".format(len(data)))
            return data
        except Exception as e:
            print("Error loading CSV file: {}".format(str(e)))
            sys.exit(1)
    
    def setup_ssl_context(self):
        """Setup SSL context with certificate authentication"""
        auth_config = self.config.get('authentication', {})
        auth_type = auth_config.get('type', 'none')
        
        if auth_type == 'certificate':
            cert_file = auth_config.get('cert_file')
            key_file = auth_config.get('key_file')
            password = auth_config.get('password_cert', '')
            
            if cert_file and key_file and os.path.exists(cert_file) and os.path.exists(key_file):
                print("Using certificate authentication:")
                print("  Certificate: {}".format(cert_file))
                print("  Private Key: {}".format(key_file))
                print("  Password: {}".format('*' * len(password) if password else 'None'))
                return cert_file, key_file, password
            else:
                print("Warning: Certificate files not found, proceeding without certificate authentication")
                return None, None, None
        
        return None, None, None
    
    def make_api_request(self, json_request, test_name):
        """Make API request with detailed logging"""
        api_config = self.config.get('api_config', {})
        settings = self.config.get('settings', {})
        
        # Prepare URL
        base_url = api_config.get('base_url', '')
        endpoint = api_config.get('endpoint', '')
        url = base_url + endpoint
        
        # Prepare headers
        headers = api_config.get('headers', {})
        
        print("\n" + "="*60)
        print("API REQUEST DETAILS")
        print("="*60)
        print("URL: {}".format(url))
        print("Method: {}".format(api_config.get('method', 'POST')))
        print("Headers: {}".format(json.dumps(headers, indent=2)))
        
        # Prepare request data
        try:
            request_data = json.loads(json_request) if isinstance(json_request, str) else json_request
            print("Request Data: {}".format(json.dumps(request_data, indent=2)))
        except ValueError as e:
            print("Error parsing JSON request: {}".format(str(e)))
            return {
                'test_name': test_name,
                'status_code': 'ERROR',
                'response_time': 0,
                'response_body': 'Invalid JSON in request: {}'.format(str(e)),
                'success': False,
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
        
        # Make the request
        start_time = time.time()
        try:
            method = api_config.get('method', 'POST').upper()
            timeout = api_config.get('timeout', 30)
            verify_ssl = settings.get('verify_ssl', False)
            
            # Setup certificate authentication
            cert_file, key_file, cert_password = self.setup_ssl_context()
            
            # Create request
            if method == 'POST':
                data = json.dumps(request_data)
                req = urllib2.Request(url, data, headers)
            elif method == 'GET':
                # Add parameters to URL for GET request
                if request_data:
                    params = '&'.join(['{}={}'.format(k, v) for k, v in request_data.items()])
                    url = '{}?{}'.format(url, params)
                req = urllib2.Request(url, headers=headers)
            else:
                return {
                    'test_name': test_name,
                    'status_code': 'ERROR',
                    'response_time': 0,
                    'response_body': 'Unsupported HTTP method: {}'.format(method),
                    'success': False,
                    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
            
            # Create SSL context for certificate authentication
            if cert_file and key_file:
                ssl_context = ssl.create_default_context()
                if not verify_ssl:
                    ssl_context.check_hostname = False
                    ssl_context.verify_mode = ssl.CERT_NONE
                
                # Load client certificate
                ssl_context.load_cert_chain(cert_file, key_file, cert_password)
                
                # Make the request with SSL context
                response = urllib2.urlopen(req, timeout=timeout, context=ssl_context)
            else:
                # Make request without certificate
                response = urllib2.urlopen(req, timeout=timeout)
            
            response_time = round((time.time() - start_time) * 1000, 2)  # Convert to milliseconds
            
            # Get response data
            response_body = response.read()
            status_code = response.getcode()
            
            print("\n" + "="*60)
            print("API RESPONSE DETAILS")
            print("="*60)
            print("Status Code: {}".format(status_code))
            print("Response Time: {}ms".format(response_time))
            print("Response Headers:")
            for header, value in response.info().items():
                print("  {}: {}".format(header, value))
            
            # Try to parse JSON response
            try:
                if PYTHON3:
                    response_body_str = response_body.decode('utf-8')
                else:
                    response_body_str = response_body
                
                # Try to parse as JSON
                try:
                    response_json = json.loads(response_body_str)
                    print("Response Body (JSON):")
                    print(json.dumps(response_json, indent=2))
                    response_body = response_json
                except:
                    print("Response Body (Text):")
                    print(response_body_str)
                    response_body = response_body_str
                    
            except Exception as e:
                print("Error processing response body: {}".format(str(e)))
                response_body = str(response_body)
            
            return {
                'test_name': test_name,
                'status_code': status_code,
                'response_time': response_time,
                'response_body': response_body,
                'success': status_code < 400,
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'url': url
            }
            
        except urllib2.HTTPError as e:
            response_time = round((time.time() - start_time) * 1000, 2)
            
            print("\n" + "="*60)
            print("HTTP ERROR RESPONSE")
            print("="*60)
            print("Status Code: {}".format(e.code))
            print("Response Time: {}ms".format(response_time))
            print("Error Headers:")
            for header, value in e.headers.items():
                print("  {}: {}".format(header, value))
            
            # Get error response body
            try:
                error_body = e.read()
                if PYTHON3:
                    error_body_str = error_body.decode('utf-8')
                else:
                    error_body_str = error_body
                
                print("Error Response Body:")
                print(error_body_str)
                
                # Try to parse as JSON
                try:
                    error_json = json.loads(error_body_str)
                    print("Error Response (JSON):")
                    print(json.dumps(error_json, indent=2))
                    error_body = error_json
                except:
                    error_body = error_body_str
                    
            except Exception as read_error:
                print("Error reading error response: {}".format(str(read_error)))
                error_body = str(e)
            
            return {
                'test_name': test_name,
                'status_code': e.code,
                'response_time': response_time,
                'response_body': error_body,
                'success': False,
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
        except urllib2.URLError as e:
            response_time = round((time.time() - start_time) * 1000, 2)
            print("\n" + "="*60)
            print("URL ERROR")
            print("="*60)
            print("Error: {}".format(str(e)))
            print("Response Time: {}ms".format(response_time))
            
            return {
                'test_name': test_name,
                'status_code': 'CONNECTION_ERROR',
                'response_time': response_time,
                'response_body': 'Connection error: {}'.format(str(e)),
                'success': False,
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
        except ssl.SSLError as e:
            response_time = round((time.time() - start_time) * 1000, 2)
            print("\n" + "="*60)
            print("SSL ERROR")
            print("="*60)
            print("Error: {}".format(str(e)))
            print("Response Time: {}ms".format(response_time))
            
            return {
                'test_name': test_name,
                'status_code': 'SSL_ERROR',
                'response_time': response_time,
                'response_body': 'SSL Error: {}'.format(str(e)),
                'success': False,
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
        except Exception as e:
            response_time = round((time.time() - start_time) * 1000, 2)
            print("\n" + "="*60)
            print("UNEXPECTED ERROR")
            print("="*60)
            print("Error: {}".format(str(e)))
            print("Response Time: {}ms".format(response_time))
            
            return {
                'test_name': test_name,
                'status_code': 'ERROR',
                'response_time': response_time,
                'response_body': 'Unexpected error: {}'.format(str(e)),
                'success': False,
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
    
    def run_tests(self, csv_file):
        """Run all tests from CSV file"""
        print("Starting API tests with detailed logging...")
        print("=" * 60)
        
        # Load test data
        data = self.load_csv_data(csv_file)
        
        # Get column mappings from config
        excel_config = self.config.get('excel_config', {})
        request_col = excel_config.get('request_column', 'json_request')
        test_name_col = excel_config.get('test_name_column', 'test_name')
        expected_status_col = excel_config.get('expected_status_column', 'expected_status')
        
        # Process each test
        total_tests = len(data)
        for index, row in enumerate(data):
            test_name = row[test_name_col]
            json_request = row[request_col]
            expected_status = row.get(expected_status_col, None)
            
            print("\n" + "="*80)
            print("RUNNING TEST {}/{}: {}".format(index + 1, total_tests, test_name))
            print("="*80)
            
            # Make API request
            result = self.make_api_request(json_request, test_name)
            
            # Add expected status comparison
            if expected_status is not None:
                result['expected_status'] = int(expected_status)
                result['status_match'] = result['status_code'] == int(expected_status)
            
            self.results.append(result)
            
            # Print immediate result
            status_icon = "✓" if result['success'] else "✗"
            print("\n" + "="*60)
            print("TEST RESULT")
            print("="*60)
            print("{} Status: {} | Time: {}ms".format(
                status_icon, 
                result['status_code'], 
                result['response_time']
            ))
            
            # Wait between requests
            if index < total_tests - 1:  # Don't wait after the last request
                interval = self.config.get('settings', {}).get('request_interval', 2)
                print("Waiting {} seconds before next request...".format(interval))
                time.sleep(interval)
        
        print("\n" + "="*80)
        print("ALL TESTS COMPLETED!")
        print("="*80)
        
        return self.results
    
    def generate_summary_table(self):
        """Generate and display summary table"""
        if not self.results:
            print("No test results to summarize")
            return
        
        # Display table header
        print("\n" + "=" * 100)
        print("TEST RESULTS SUMMARY")
        print("=" * 100)
        
        # Print table header
        header = "| {:<25} | {:<12} | {:<15} | {:<7} | {:<19} |".format(
            "Test Name", "Status Code", "Response Time (ms)", "Success", "Timestamp"
        )
        if 'expected_status' in self.results[0]:
            header += " {:<15} | {:<12} |".format("Expected Status", "Status Match")
        
        print(header)
        print("-" * len(header))
        
        # Print each result
        for result in self.results:
            row = "| {:<25} | {:<12} | {:<15} | {:<7} | {:<19} |".format(
                result['test_name'][:25],
                str(result['status_code']),
                str(result['response_time']),
                'Yes' if result['success'] else 'No',
                result['timestamp']
            )
            
            # Add expected status comparison if available
            if 'expected_status' in result:
                row += " {:<15} | {:<12} |".format(
                    str(result['expected_status']),
                    'Yes' if result.get('status_match', False) else 'No'
                )
            
            print(row)
        
        # Summary statistics
        total_tests = len(self.results)
        successful_tests = sum(1 for r in self.results if r['success'])
        failed_tests = total_tests - successful_tests
        
        print("\nSUMMARY STATISTICS:")
        print("-" * 30)
        print("Total Tests: {}".format(total_tests))
        print("Successful: {}".format(successful_tests))
        print("Failed: {}".format(failed_tests))
        print("Success Rate: {:.1f}%".format((successful_tests / float(total_tests)) * 100))
        
        # Average response time
        avg_response_time = sum(r['response_time'] for r in self.results) / float(total_tests)
        print("Average Response Time: {:.2f}ms".format(avg_response_time))
    
    def save_results_to_file(self, filename="test_results_detailed.json"):
        """Save detailed results to JSON file"""
        try:
            with open(filename, 'w') as f:
                json.dump(self.results, f, indent=2)
            print("\nDetailed results saved to: {}".format(filename))
        except Exception as e:
            print("Error saving results: {}".format(str(e)))

def main():
    """Main function to run the API tester"""
    print("API Tester with Detailed Response Logging")
    print("=" * 50)
    
    # Check if CSV file is provided as argument
    if len(sys.argv) > 1:
        csv_file = sys.argv[1]
    else:
        csv_file = "sample_data_from_excel.csv"
    
    # Check if CSV file exists
    if not os.path.exists(csv_file):
        print("CSV file '{}' not found. Please provide a valid CSV file.".format(csv_file))
        print("Usage: python api_tester_with_logging.py [test_file.csv]")
        sys.exit(1)
    
    # Initialize and run tests
    tester = LoggingAPITester()
    results = tester.run_tests(csv_file)
    
    # Generate summary
    tester.generate_summary_table()
    
    # Save results
    tester.save_results_to_file()
    
    print("\nAPI testing completed successfully!")

if __name__ == "__main__":
    main()
