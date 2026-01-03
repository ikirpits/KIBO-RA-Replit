# KIBO Requirements Auditor - Replit Setup

This application is now configured to run on Replit!

## Quick Start

1. **Import this repository** into Replit
2. **Click "Run"** - Replit will automatically:
   - Install all dependencies from `requirements.txt`
   - Start the Flask web server
   - Open the webview with your application

## What This App Does

The KIBO Requirements Auditor is an automated governance enforcement tool that:
- Assesses requirements for 7 risk categories (ambiguity, complexity, security, data integrity, compliance, user error, performance)
- Provides sprint planning gates
- Generates COBIT 2019 governance alignment reports
- Creates audit trails for requirement lifecycle management

## Usage

1. **Single Requirement Assessment**: Enter one requirement and get detailed risk scores
2. **Batch Assessment**: Enter multiple requirements (one per line) or upload a CSV file
3. **Export Results**: Download assessment results as Excel files

## Features

- **Web Interface**: Easy-to-use web UI for entering requirements
- **Real-time Assessment**: Get instant risk scores and governance signals
- **Visual Heatmaps**: See risk patterns across multiple requirements
- **COBIT Alignment**: Automatic mapping to COBIT 2019 governance objectives
- **Sprint Readiness Gates**: Know if requirements are ready for sprint commitment

## Technical Details

- **Backend**: Flask (Python)
- **ML Models**: SentenceTransformer + BERT4RE for semantic analysis
- **Output Formats**: JSON, Excel, PNG heatmaps

## First Run

On first run, the application will download ML models (~500MB). This may take a few minutes. Subsequent runs will be much faster as models are cached.

## Troubleshooting

- **Slow first run**: Normal - models are downloading
- **Port errors**: Replit handles this automatically
- **Memory issues**: The app uses ~2-3GB RAM with models loaded

## Files

- `main.py` - Entry point for Replit
- `app.py` - Flask web application
- `krr1.py` - Core risk assessment engine
- `.replit` - Replit configuration
- `requirements.txt` - Python dependencies

