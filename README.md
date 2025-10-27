# WWSPOC - API Testing Application

A comprehensive Python-based API testing application designed for BetaNXT API endpoints with certificate authentication, Excel integration, and detailed response analysis.

## 🚀 **Features**

- **📊 Excel Integration**: Reads test requests from Excel files (`Sample JSON Upload.xlsx`)
- **🔐 Certificate Authentication**: Full support for PFX/PEM certificate-based authentication
- **⚡ Rate Limiting**: Configurable intervals between API calls (default: 2 seconds)
- **📈 Response Analysis**: Detailed tables with status codes, response times, and success rates
- **🛡️ Error Handling**: Comprehensive error handling for SSL, connection, and HTTP errors
- **📋 Results Export**: Detailed JSON results with timestamps and response data
- **🔧 Configurable**: JSON-based configuration for API endpoints, headers, and settings

## 📁 **Repository Structure**

```
wwspoc/
├── api_tester_enhanced.py          # Main API testing application
├── config.json                     # API configuration
├── read_excel_direct.py           # Excel file reader utility
├── requirements.txt               # Python dependencies
├── README.md                      # This documentation
├── .gitignore                     # Git ignore rules
├── Sample JSON Upload.xlsx        # Test data Excel file
├── sample_data_from_excel.csv    # Converted CSV test data
├── test_results.json             # Generated test results
├── certificate_proper.pem         # Client certificate
├── private_key_no_password.pem    # Private key
└── api-client-internaluse.betasys.com.pfx  # Original PFX certificate
```

## 🛠️ **Installation**

1. **Clone the repository**:
```bash
git clone https://github.com/YOUR_USERNAME/wwspoc.git
cd wwspoc
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Configure your API settings** in `config.json`

## ⚙️ **Configuration**

The application uses `config.json` for configuration:

```json
{
    "api_config": {
        "base_url": "https://apigateway.betasys.com",
        "endpoint": "/v1/ExecutedTrades/CreateExecutedTrade",
        "method": "POST",
        "timeout": 30,
        "headers": {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "Firmid": "0002",
            "Consumerid": "internaluse"
        }
    },
    "authentication": {
        "type": "certificate",
        "cert_file": "certificate_proper.pem",
        "key_file": "private_key_no_password.pem",
        "consumer_id": "internaluse",
        "password_cert": ""
    },
    "settings": {
        "request_interval": 2,
        "max_retries": 3,
        "verify_ssl": false,
        "output_format": "table"
    }
}
```

## 🚀 **Usage**

### **Test API with Excel Data**
```bash
python api_tester_enhanced.py sample_data_from_excel.csv
```

### **Read Excel and Create CSV**
```bash
python read_excel_direct.py
```

### **Test with Custom Data**
```bash
python api_tester_enhanced.py your_test_file.csv
```

## 📊 **Excel File Format**

Your Excel file should contain a `JSON` column with test requests:

| JSON |
|------|
| `{"requestHeader": {...}, "createExecutedTradeRequest": {...}}` |
| `{"requestHeader": {...}, "createExecutedTradeRequest": {...}}` |

## 📈 **Output Example**

```
Enhanced API Tester with Certificate Authentication
=======================================================
Configuration loaded successfully from config.json
Starting API tests with certificate authentication...
============================================================
CSV file loaded successfully: 3 rows found
Running test 1/3: Test 1
Using certificate authentication:
  Certificate: certificate_proper.pem
  Private Key: private_key_no_password.pem
  Password: None
  ✓ Status: 200 | Time: 245.67ms
  Waiting 2 seconds before next request...

====================================================================================================
TEST RESULTS SUMMARY
====================================================================================================
| Test Name | Status Code | Response Time (ms) | Success | Timestamp           |
|-----------|-------------|-------------------|---------|---------------------|
| Test 1    | 200         | 245.67            | Yes     | 2024-01-01 10:30:15 |

SUMMARY STATISTICS:
------------------------------
Total Tests: 3
Successful: 2
Failed: 1
Success Rate: 66.7%
Average Response Time: 198.45ms
```

## 🔐 **Certificate Authentication**

The application supports certificate-based authentication:

1. **PFX to PEM Conversion**: Automatically converts PFX certificates to PEM format
2. **Password Protection**: Supports password-protected private keys
3. **SSL Context**: Properly configured SSL context for certificate authentication
4. **Multiple Formats**: Supports both password-protected and password-free private keys

## 🛡️ **Error Handling**

- **SSL Errors**: `SSLV3_ALERT_BAD_CERTIFICATE` - Certificate authorization issues
- **Connection Errors**: Network connectivity problems
- **Timeout Errors**: Request timeout handling
- **HTTP Errors**: 4xx and 5xx status code handling
- **JSON Errors**: Invalid JSON request format handling

## 🔧 **Troubleshooting**

### **Common Issues**

1. **Certificate Authorization Error**:
   - Error: `SSLV3_ALERT_BAD_CERTIFICATE`
   - Solution: Contact API provider to authorize your certificate

2. **Connection Errors**:
   - Check network connectivity
   - Verify API endpoint availability
   - Check firewall settings

3. **Excel File Issues**:
   - Ensure Excel file has a `JSON` column
   - Verify JSON format is valid
   - Check file permissions

### **Debug Mode**

Enable detailed logging by modifying the configuration:
```json
{
    "settings": {
        "verify_ssl": false,
        "debug": true
    }
}
```

## 📋 **API Endpoint Details**

- **Base URL**: `https://apigateway.betasys.com`
- **Endpoint**: `/v1/ExecutedTrades/CreateExecutedTrade`
- **Method**: POST
- **Authentication**: Client Certificate Required
- **Content-Type**: application/json

## 🎯 **Use Cases**

1. **API Testing**: Automated testing of BetaNXT API endpoints
2. **Trade Execution**: Testing trade execution requests
3. **Performance Monitoring**: Response time analysis
4. **Error Analysis**: Comprehensive error reporting
5. **Regression Testing**: Automated test suite execution

## 📞 **Support**

For issues related to:
- **Certificate Authorization**: Contact BetaNXT Support
- **API Endpoints**: Check BetaNXT API Documentation
- **Application Issues**: Check this repository's Issues section

## 📄 **License**

This project is proprietary and confidential. All rights reserved.

---

**Note**: This application is specifically designed for BetaNXT API testing with certificate authentication. Ensure proper authorization before using with production endpoints.
