#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Startup script for the Web-based API Testing Application
"""

import os
import sys
import webbrowser
import time
from threading import Timer

def open_browser():
    """Open browser after a short delay"""
    time.sleep(1.5)
    webbrowser.open('http://localhost:5000')

def main():
    """Main function to start the web application"""
    print("=" * 60)
    print("🚀 Starting API Testing Web Application")
    print("=" * 60)
    
    # Check if required files exist
    required_files = [
        'certificate_new.pem',
        'private_key_no_password_new.pem',
        'app.py',
        'templates/index.html'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("❌ Missing required files:")
        for file in missing_files:
            print("   - {}".format(file))
        print("\nPlease ensure all required files are present before starting the application.")
        return
    
    print("✅ All required files found")
    print("✅ Starting Flask web server...")
    print("\n🌐 Web Application will be available at: http://localhost:5000")
    print("📝 Press Ctrl+C to stop the server")
    print("💡 Open your browser and go to http://localhost:5000")
    print("=" * 60)
    
    # Start the Flask application
    try:
        from app import app
        app.run(debug=False, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n\n👋 Application stopped by user")
    except Exception as e:
        print("\n❌ Error starting application: {}".format(str(e)))
        print("Please check that all dependencies are installed:")
        print("pip install -r requirements.txt")

if __name__ == "__main__":
    main()
