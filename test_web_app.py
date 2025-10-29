#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test script for the web application
"""

import requests
import time
import json

def test_web_app():
    """Test the web application endpoints"""
    base_url = "http://localhost:5000"
    
    print("Testing Web Application...")
    print("=" * 40)
    
    # Test 1: Check if the main page loads
    try:
        response = requests.get(base_url, timeout=5)
        if response.status_code == 200:
            print("✅ Main page loads successfully")
        else:
            print(f"❌ Main page failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Cannot connect to web app: {str(e)}")
        return False
    
    # Test 2: Test file upload endpoint
    try:
        # Create a test Excel file
        import pandas as pd
        
        test_data = [
            {"test_name": "Test 1", "json_request": '{"test": "data1"}'},
            {"test_name": "Test 2", "json_request": '{"test": "data2"}'}
        ]
        
        df = pd.DataFrame(test_data)
        df.to_excel("test_upload.xlsx", index=False)
        
        # Test upload
        with open("test_upload.xlsx", "rb") as f:
            files = {"file": f}
            response = requests.post(f"{base_url}/upload", files=files, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                print("✅ File upload works correctly")
                print(f"   Found {len(data.get('data', []))} test cases")
            else:
                print(f"❌ File upload failed: {data.get('error')}")
        else:
            print(f"❌ File upload endpoint failed: {response.status_code}")
    
    except Exception as e:
        print(f"❌ File upload test failed: {str(e)}")
    
    # Test 3: Test run_tests endpoint
    try:
        test_cases = [
            {"test_name": "Test 1", "json_request": '{"test": "data1"}'}
        ]
        
        config = {
            "base_url": "https://qa-apigateway.betasys.com",
            "endpoint": "/v1/ExecutedTrades/CreateExecutedTrade",
            "consumer_id": "internaluse",
            "firm_id": "0002"
        }
        
        response = requests.post(
            f"{base_url}/run_tests",
            json={"test_cases": test_cases, "config": config},
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                print("✅ API testing works correctly")
                print(f"   Success rate: {data.get('summary', {}).get('success_rate', 0)}%")
            else:
                print(f"❌ API testing failed: {data.get('error')}")
        else:
            print(f"❌ API testing endpoint failed: {response.status_code}")
    
    except Exception as e:
        print(f"❌ API testing failed: {str(e)}")
    
    print("=" * 40)
    print("Web application test completed!")
    
    # Clean up
    try:
        import os
        if os.path.exists("test_upload.xlsx"):
            os.remove("test_upload.xlsx")
    except:
        pass

if __name__ == "__main__":
    test_web_app()
