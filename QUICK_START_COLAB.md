# Quick Start: Google Colab + GitHub Pages

## 5-Minute Setup Guide

### Step 1: Google Colab Backend (2 minutes)

1. **Open Colab**: https://colab.research.google.com
2. **Create new notebook**
3. **Run this code**:

```python
# Install packages
!pip install -q flask flask-cors flask-ngrok sentence-transformers transformers torch pandas numpy matplotlib scikit-learn openpyxl

# Upload files (click "Choose Files" when prompted)
from google.colab import files
uploaded = files.upload()

# Start server
from flask_ngrok import run_with_ngrok
from colab_backend import app

run_with_ngrok(app)
app.run()
```

4. **Copy the ngrok URL** that appears (e.g., `https://abc123.ngrok.io`)

### Step 2: GitHub Pages Frontend (3 minutes)

1. **Create GitHub repo**: https://github.com/new (make it **public**)
2. **Upload files**:
   - `index_github.html` → rename to `index.html`
   - `static/style.css`
   - `static/script_github.js`
3. **Enable GitHub Pages**:
   - Settings → Pages → Source: `main` branch → `/ (root)` → Save
4. **Your site**: `https://YOUR_USERNAME.github.io/REPO_NAME`
5. **Configure API**: Click "Configure" button → Enter your ngrok URL

### Step 3: Done! 🎉

Your app is now live and completely free!

---

## Files Needed

### For Colab:
- `krr1.py`
- `colab_backend.py`

### For GitHub Pages:
- `index_github.html` (rename to `index.html`)
- `static/style.css`
- `static/script_github.js`

---

## Notes

- ⚠️ Colab sessions timeout after ~90 min
- ⚠️ ngrok URLs change when you restart (free tier)
- ✅ 12GB RAM in Colab (plenty for your models!)
- ✅ GitHub Pages is completely free

For detailed instructions, see `COLAB_GITHUB_SETUP.md`


