# API Tester Application

A Python-based application that reads JSON requests from Excel files and tests API endpoints with configurable settings, authentication, and response summarization.

## Features

- **Excel Integration**: Reads test requests from Excel files
- **Configurable API Settings**: JSON configuration for endpoints, authentication, and settings
- **Multiple Authentication Types**: Support for certificate-based and API key authentication
- **Rate Limiting**: Configurable intervals between API calls (default: 2 seconds)
- **Response Summarization**: Detailed table with status codes, response times, and success rates
- **Error Handling**: Comprehensive error handling for timeouts, connection errors, and invalid requests
- **Results Export**: Save detailed results to JSON file

## Installation

1. Install required dependencies:
```bash
pip install -r requirements.txt
```

2. Create a sample Excel file (optional):
```bash
python create_sample_excel.py
```

## Configuration

Edit `config.json` to configure your API settings:

```json
{
    "api_config": {
        "base_url": "https://api.example.com",
        "endpoint": "/v1/test",
        "method": "POST",
        "timeout": 30,
        "headers": {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
    },
    "authentication": {
        "type": "certificate",
        "cert_file": "path/to/certificate.pem",
        "key_file": "path/to/private_key.pem",
        "consumer_id": "your_consumer_id_here",
        "api_key": "your_api_key_here"
    },
    "settings": {
        "request_interval": 2,
        "max_retries": 3,
        "verify_ssl": true,
        "output_format": "table"
    },
    "excel_config": {
        "request_column": "json_request",
        "test_name_column": "test_name",
        "expected_status_column": "expected_status"
    }
}
```

### Authentication Types

1. **Certificate Authentication**:
   - Set `"type": "certificate"`
   - Provide `cert_file` and `key_file` paths

2. **API Key Authentication**:
   - Set `"type": "api_key"`
   - Provide `api_key` value

3. **No Authentication**:
   - Set `"type": "none"` or omit the authentication section

## Excel File Format

Your Excel file should contain the following columns:

| Column | Description | Required |
|--------|-------------|----------|
| `test_name` | Name/description of the test | Yes |
| `json_request` | JSON request payload | Yes |
| `expected_status` | Expected HTTP status code | No |
| `description` | Additional test description | No |

### Sample Excel Data

| test_name | json_request | expected_status | description |
|-----------|--------------|-----------------|-------------|
| Test 1 - Valid Request | `{"user_id": "12345", "action": "get_profile"}` | 200 | Valid user profile request |
| Test 2 - Invalid User | `{"user_id": "invalid_user", "action": "get_profile"}` | 404 | Invalid user ID request |

## Usage

### Basic Usage
```bash
python api_tester.py
```
This will use the default `test_requests.xlsx` file.

### Custom Excel File
```bash
python api_tester.py your_test_file.xlsx
```

### Create Sample Data
```bash
python create_sample_excel.py
```

## Output

The application provides:

1. **Real-time Progress**: Shows test execution progress with status codes and response times
2. **Summary Table**: Detailed table with all test results
3. **Statistics**: Success rate, average response time, and test counts
4. **JSON Export**: Detailed results saved to `test_results.json`

### Sample Output

```
API Tester Application
==============================
Configuration loaded successfully from config.json
Excel file loaded successfully: 4 rows found
Starting API tests...
==================================================
Running test 1/4: Test 1 - Valid Request
  ✓ Status: 200 | Time: 245.67ms
  Waiting 2 seconds before next request...
Running test 2/4: Test 2 - Invalid User
  ✗ Status: 404 | Time: 198.23ms
  Waiting 2 seconds before next request...

================================================================================
TEST RESULTS SUMMARY
================================================================================
| Test Name              | Status Code | Response Time (ms) | Success | Timestamp           | Expected Status | Status Match |
|------------------------|-------------|-------------------|---------|---------------------|-----------------|--------------|
| Test 1 - Valid Request | 200         | 245.67            | Yes     | 2024-01-01 10:30:15 | 200             | Yes          |
| Test 2 - Invalid User  | 404         | 198.23            | No      | 2024-01-01 10:30:17 | 404             | Yes          |

SUMMARY STATISTICS:
------------------------------
Total Tests: 4
Successful: 2
Failed: 2
Success Rate: 50.0%
Average Response Time: 221.95ms
```

## Error Handling

The application handles various error scenarios:

- **Invalid JSON**: Malformed JSON in request data
- **Connection Errors**: Network connectivity issues
- **Timeouts**: Requests exceeding the configured timeout
- **SSL Errors**: Certificate validation issues
- **HTTP Errors**: 4xx and 5xx status codes

## File Structure

```
├── api_tester.py          # Main application
├── config.json           # Configuration file
├── requirements.txt      # Python dependencies
├── create_sample_excel.py # Sample data generator
├── test_requests.xlsx    # Sample Excel file (generated)
├── test_results.json     # Results export (generated)
└── README.md             # This file
```

## Customization

### Adding New Authentication Methods

Extend the `setup_authentication()` method in `APITester` class to support additional authentication types.

### Custom Response Processing

Modify the `make_api_request()` method to add custom response processing logic.

### Additional Output Formats

Extend the `generate_summary_table()` method to support CSV, XML, or other output formats.

## Troubleshooting

### Common Issues

1. **Excel File Not Found**: Ensure the Excel file exists and the path is correct
2. **Certificate Errors**: Verify certificate file paths and permissions
3. **Connection Errors**: Check network connectivity and API endpoint availability
4. **Import Errors**: Install all required dependencies using `pip install -r requirements.txt`

### Debug Mode

For detailed debugging, you can modify the configuration to set `verify_ssl: false` for testing with self-signed certificates.

## License

This project is open source and available under the MIT License.
