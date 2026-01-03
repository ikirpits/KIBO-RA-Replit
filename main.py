"""
Main entry point for Replit deployment.
This file simply imports and runs the Flask app.
"""
from app import app
import os

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    
    print("\n" + "="*60)
    print("KIBO Requirements Auditor - Replit Edition")
    print("="*60)
    print(f"\nStarting web server on port {port}...")
    print(f"Open the webview or navigate to the URL shown above.\n")
    
    app.run(debug=debug, host='0.0.0.0', port=port)

