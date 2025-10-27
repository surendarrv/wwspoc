# GitHub Repository Setup Instructions

## 🚀 **Push to GitHub Repository: wwspoc**

Follow these steps to push your API testing application to GitHub:

### **Step 1: Initialize Git Repository**
```bash
git init
```

### **Step 2: Add All Files**
```bash
git add .
```

### **Step 3: Create Initial Commit**
```bash
git commit -m "Initial commit: API Testing Application with Certificate Authentication"
```

### **Step 4: Create GitHub Repository**
1. Go to https://github.com/new
2. Repository name: `wwspoc`
3. Description: `API Testing Application with Certificate Authentication for BetaNXT API`
4. Set to **Private** (recommended for certificate files)
5. Click "Create repository"

### **Step 5: Add Remote Origin**
```bash
git remote add origin https://github.com/YOUR_USERNAME/wwspoc.git
```
Replace `YOUR_USERNAME` with your actual GitHub username.

### **Step 6: Push to GitHub**
```bash
git branch -M main
git push -u origin main
```

## 📁 **Repository Contents**

Your repository will contain:
- ✅ API testing application (`api_tester_enhanced.py`)
- ✅ Configuration files (`config.json`)
- ✅ Excel integration (`read_excel_direct.py`)
- ✅ Documentation (`README.md`)
- ✅ Dependencies (`requirements.txt`)
- ✅ Test data (`Sample JSON Upload.xlsx`)
- ✅ Certificate files (`.pem`, `.pfx`)

## 🔐 **Security Note**

Since this repository contains certificate files, it's recommended to:
1. Set the repository to **Private**
2. Consider using GitHub Secrets for sensitive data in production
3. Never commit actual production certificates to public repositories

## 🎯 **Next Steps After Push**

1. **Clone the repository** on other machines
2. **Install dependencies**: `pip install -r requirements.txt`
3. **Run the application**: `python api_tester_enhanced.py sample_data_from_excel.csv`

## 📋 **Repository Structure**
```
wwspoc/
├── api_tester_enhanced.py
├── config.json
├── read_excel_direct.py
├── requirements.txt
├── README.md
├── .gitignore
├── Sample JSON Upload.xlsx
├── sample_data_from_excel.csv
├── test_results.json
├── certificate_proper.pem
├── private_key_no_password.pem
└── api-client-internaluse.betasys.com.pfx
```
