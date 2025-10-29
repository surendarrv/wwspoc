# 🌐 Web-Based API Testing Application

A beautiful, modern web interface for testing BetaNXT API endpoints with Excel file upload, real-time results, and comprehensive reporting.

## 🚀 **Features**

### 📊 **Modern Web Interface**
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Beautiful UI**: Modern gradient design with smooth animations
- **Real-time Updates**: Live progress and results display
- **Interactive Tables**: Sortable, searchable results with JSON formatting

### 📁 **File Upload & Processing**
- **Excel Integration**: Upload `.xlsx` files directly through the browser
- **Auto-detection**: Automatically finds JSON columns in your Excel file
- **Drag & Drop**: Easy file selection with visual feedback
- **File Validation**: Ensures proper file format before processing

### ⚙️ **Configuration Management**
- **Endpoint Configuration**: Set base URL, endpoint, client app ID, and firm ID
- **Real-time Updates**: Configuration changes apply immediately
- **Persistent Settings**: Settings are remembered during the session
- **Validation**: Input validation with helpful error messages

### 📈 **Results & Reporting**
- **Tabular Display**: Side-by-side request and response data
- **Status Highlighting**: Red text for non-200 status codes
- **Summary Cards**: Quick overview of test results
- **JSON Formatting**: Pretty-printed JSON for easy reading
- **Export Functionality**: Download results as JSON file

### 🔐 **Certificate Authentication**
- **Automatic Certificate Loading**: Uses your existing PEM files
- **SSL Context Management**: Proper certificate handling
- **Error Handling**: Clear error messages for authentication issues

## 🛠️ **Installation & Setup**

### **Prerequisites**
- Python 2.7 or 3.x
- Required Python packages (see requirements.txt)
- Certificate files (certificate_new.pem, private_key_no_password_new.pem)

### **Quick Start**

1. **Install Dependencies**:
```bash
pip install -r requirements.txt
```

2. **Start the Web Application**:
```bash
python start_web_app.py
```

3. **Open Your Browser**:
   - Navigate to: `http://localhost:5000`
   - The application will open automatically

### **Windows Users**
Double-click `start_web_app.bat` to start the application with automatic dependency installation.

## 📖 **Usage Guide**

### **Step 1: Configure API Settings**
1. Set your **Base URL** (e.g., `https://qa-apigateway.betasys.com`)
2. Set your **Endpoint** (e.g., `/v1/ExecutedTrades/CreateExecutedTrade`)
3. Enter your **Client App ID** and **Firm ID**
4. Click **Save Configuration**

### **Step 2: Upload Test Data**
1. Click **"Choose Excel File"** button
2. Select your Excel file (`.xlsx` format)
3. The application will automatically process the file
4. You'll see a confirmation message with the number of test cases found

### **Step 3: Run Tests**
1. Click **"Run Tests"** button
2. Watch the real-time progress
3. Results will appear in the table below
4. Summary cards show overall statistics

### **Step 4: Analyze Results**
- **Status Column**: Green for 200, Red for errors
- **Request Data**: Left side shows what was sent
- **Response Data**: Right side shows server response
- **Timing**: Response time in milliseconds
- **Export**: Download results as JSON file

## 📊 **Excel File Format**

Your Excel file should contain a column with JSON data. The application automatically detects columns named:
- `JSON`
- `json`
- `Json`
- Or any column containing JSON data

### **Sample Excel Structure**
| JSON |
|------|
| `{"requestHeader": {...}, "createExecutedTradeRequest": {...}}` |
| `{"requestHeader": {...}, "createExecutedTradeRequest": {...}}` |

## 🎨 **UI Components**

### **Configuration Panel**
- Clean, organized form layout
- Real-time validation
- Responsive design for all screen sizes

### **File Upload Area**
- Drag-and-drop interface
- Visual feedback on file selection
- File format validation

### **Results Table**
- **Side-by-side Layout**: Request and response data
- **Status Highlighting**: Color-coded status codes
- **JSON Formatting**: Pretty-printed for readability
- **Scrollable Content**: Handle large responses
- **Responsive Design**: Works on all devices

### **Summary Cards**
- **Total Tests**: Number of tests run
- **Successful**: Tests that returned 200
- **Failed**: Tests with errors
- **Success Rate**: Percentage of successful tests

## 🔧 **Technical Details**

### **Backend (Flask)**
- **RESTful API**: Clean API endpoints for all operations
- **File Processing**: Pandas-based Excel file processing
- **Certificate Authentication**: OpenSSL integration
- **Error Handling**: Comprehensive error management
- **JSON Export**: Structured data export

### **Frontend (HTML/CSS/JavaScript)**
- **Modern CSS**: Flexbox and Grid layouts
- **Responsive Design**: Mobile-first approach
- **Interactive Elements**: Smooth animations and transitions
- **Real-time Updates**: AJAX-based communication
- **JSON Formatting**: Client-side JSON pretty-printing

### **Security Features**
- **Input Validation**: Server-side validation of all inputs
- **File Type Checking**: Only Excel files accepted
- **Certificate Security**: Proper SSL certificate handling
- **Error Sanitization**: Safe error message display

## 🚀 **Advanced Features**

### **Real-time Progress**
- Live updates during test execution
- Progress indicators
- Status messages

### **Export Functionality**
- Download results as JSON
- Structured data format
- Includes all test details

### **Error Handling**
- Clear error messages
- Detailed error information
- Graceful failure handling

### **Performance Monitoring**
- Response time tracking
- Success rate calculation
- Performance metrics

## 📱 **Responsive Design**

The application is fully responsive and works on:
- **Desktop**: Full-featured experience
- **Tablet**: Optimized layout
- **Mobile**: Touch-friendly interface

## 🔍 **Troubleshooting**

### **Common Issues**

1. **"No file uploaded"**:
   - Ensure you select an Excel file
   - Check file format (.xlsx or .xls)

2. **"Certificate not found"**:
   - Ensure certificate files are in the project directory
   - Check file names match configuration

3. **"Connection error"**:
   - Verify API endpoint URL
   - Check network connectivity
   - Confirm certificate authorization

4. **"Invalid JSON"**:
   - Check Excel file format
   - Ensure JSON column contains valid JSON
   - Verify data structure

### **Debug Mode**
Enable debug mode by setting `debug=True` in `app.py` for detailed error information.

## 🎯 **Best Practices**

1. **File Organization**: Keep certificate files in the project directory
2. **Test Data**: Use well-structured JSON in Excel files
3. **Configuration**: Double-check API settings before running tests
4. **Results**: Export results for record-keeping
5. **Security**: Keep certificate files secure and don't share them

## 📞 **Support**

For issues or questions:
1. Check the troubleshooting section
2. Verify all dependencies are installed
3. Ensure certificate files are present
4. Check API endpoint availability

---

**🎉 Enjoy testing your APIs with this beautiful, modern web interface!**
