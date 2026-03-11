#!/usr/bin/env python3
"""
EV Analytics Platform - Startup Script
======================================
This script starts the Flask web application for the EV Analytics Platform.

Usage:
    python start_app.py
    
The application will be available at http://localhost:5000
"""

import os
import sys
import webbrowser
from threading import Timer

def open_browser():
    """Open the browser after a short delay"""
    webbrowser.open('http://localhost:5000')

def main():
    """Main startup function"""
    print("=" * 60)
    print("  Electric Vehicle (EV) Analytics Platform")
    print("=" * 60)
    print()
    print("Starting Flask application...")
    print()
    
    # Change to the flask_app directory
    flask_app_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flask_app')
    os.chdir(flask_app_dir)
    
    # Add the directory to Python path
    sys.path.insert(0, flask_app_dir)
    
    # Import and run the app
    from app import app
    
    print("Features:")
    print("  - 3 Interactive Scenarios (Charging, Battery, Models)")
    print("  - 3 Comprehensive Dashboards")
    print("  - 5-Scene Interactive Story")
    print("  - 25+ Interactive Visualizations")
    print("  - Real-time Data Filtering")
    print()
    print("URLs:")
    print("  - Home:        http://localhost:5000")
    print("  - Scenario 1:  http://localhost:5000/scenario1")
    print("  - Scenario 2:  http://localhost:5000/scenario2")
    print("  - Scenario 3:  http://localhost:5000/scenario3")
    print("  - Story:       http://localhost:5000/story")
    print()
    
    # Open browser after 1.5 seconds
    Timer(1.5, open_browser).start()
    
    print("Press CTRL+C to stop the server")
    print("=" * 60)
    print()
    
    # Run the Flask app
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)

if __name__ == '__main__':
    main()
