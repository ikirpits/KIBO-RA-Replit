"""
Quick Start Script for Google Colab
Copy-paste this into a Colab cell to set everything up automatically
"""

# Step 1: Install packages
print("Step 1: Installing packages...")
!pip install -q flask flask-cors flask-ngrok sentence-transformers transformers torch pandas numpy matplotlib scikit-learn openpyxl
print("✓ Packages installed")

# Step 2: Upload files
print("\nStep 2: Upload krr1.py and colab_backend.py")
print("Please upload the files using the file uploader that appears below:")
from google.colab import files
uploaded = files.upload()

# Step 3: Start backend
print("\nStep 3: Starting backend server...")
print("="*60)
print("IMPORTANT: Copy the ngrok URL that appears below!")
print("You'll need it to configure your GitHub Pages frontend.")
print("="*60)
print()

from flask_ngrok import run_with_ngrok
from colab_backend import app

run_with_ngrok(app)
app.run()

# The server will start and print an ngrok URL like: https://abc123.ngrok.io
# Copy that URL and use it in your GitHub Pages frontend configuration


