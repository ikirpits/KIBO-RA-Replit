# Free Setup: GitHub Pages + Google Colab

This guide shows you how to deploy your KIBO Requirements Auditor completely free using:
- **Frontend**: GitHub Pages (free static hosting)
- **Backend**: Google Colab (12GB RAM, free)
- **Connection**: REST API via ngrok tunnel

---

## Architecture

```
┌─────────────────┐         HTTP REST API         ┌──────────────────┐
│  GitHub Pages   │ ───────────────────────────>  │  Google Colab    │
│   (Frontend)    │                                │   (Backend ML)   │
│                 │ <───────────────────────────  │                  │
│  - HTML/CSS/JS  │         JSON Response          │  - Flask API     │
│  - Static files │                                │  - ML Models     │
└─────────────────┘                                └──────────────────┘
                                                           │
                                                           │ ngrok
                                                           │
                                                           ▼
                                                  ┌──────────────────┐
                                                  │   Public URL     │
                                                  │  (ngrok tunnel)  │
                                                  └──────────────────┘
```

---

## Step 1: Setup Google Colab Backend

### 1.1 Open Google Colab

1. Go to https://colab.research.google.com
2. Sign in with your Google account
3. Create a new notebook: **File → New Notebook**

### 1.2 Install Dependencies

Add this code cell and run it:

```python
# Install required packages
!pip install flask flask-cors flask-ngrok sentence-transformers transformers torch pandas numpy matplotlib scikit-learn openpyxl
```

### 1.3 Upload Your Files

**Option A: Direct Upload**
1. Create a new code cell
2. Run this to upload files:

```python
from google.colab import files
uploaded = files.upload()
```

3. Upload: `krr1.py` and `colab_backend.py`

**Option B: Clone from GitHub** (if you have a repo)

```python
!git clone https://github.com/YOUR_USERNAME/kibo-ra.git
%cd kibo-ra
```

### 1.4 Start the Backend

Add this code cell:

```python
from flask_ngrok import run_with_ngrok
from colab_backend import app

run_with_ngrok(app)  # This will print a public URL like: https://xxx-xxx-xxx.ngrok.io
app.run()
```

**Important**: Copy the ngrok URL that appears (e.g., `https://abc123.ngrok.io`)

---

## Step 2: Setup GitHub Pages Frontend

### 2.1 Create GitHub Repository

1. Go to https://github.com/new
2. Create a new repository (e.g., `kibo-ra-frontend`)
3. **Important**: Make it **public** (required for free GitHub Pages)

### 2.2 Prepare Files

Create this folder structure:

```
kibo-ra-frontend/
├── index.html          (use index_github.html)
├── static/
│   ├── style.css      (copy from your static/ folder)
│   └── script_github.js  (use the new script_github.js)
└── README.md
```

### 2.3 Upload to GitHub

**Option A: Using GitHub Web Interface**

1. In your repository, click **Upload files**
2. Upload:
   - `index_github.html` → rename to `index.html`
   - `static/style.css`
   - `static/script_github.js`

**Option B: Using Git**

```bash
git init
git add .
git commit -m "Initial commit - GitHub Pages frontend"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/kibo-ra-frontend.git
git push -u origin main
```

### 2.4 Enable GitHub Pages

1. Go to your repository on GitHub
2. Click **Settings** tab
3. Scroll to **Pages** section
4. Under **Source**, select **Deploy from a branch**
5. Select **main** branch and **/ (root)** folder
6. Click **Save**
7. Your site will be available at: `https://YOUR_USERNAME.github.io/kibo-ra-frontend`

---

## Step 3: Connect Frontend to Backend

### 3.1 Configure API URL

1. Open your GitHub Pages site
2. Click the **"Configure"** button in the header
3. Enter your Colab ngrok URL (e.g., `https://abc123.ngrok.io`)
4. Click OK

The URL will be saved in your browser's localStorage.

### 3.2 Test Connection

1. Enter a test requirement
2. Click "Assess Requirement"
3. If it works, you should see results!

---

## Step 4: Make ngrok URL Persistent (Optional)

**Problem**: ngrok free URLs change every time you restart Colab.

**Solution Options**:

### Option A: Use ngrok Account (Free)

1. Sign up at https://dashboard.ngrok.com/signup (free)
2. Get your authtoken from dashboard
3. In Colab, run:

```python
!ngrok config add-authtoken YOUR_AUTH_TOKEN
```

4. Use a custom domain:

```python
from pyngrok import ngrok
public_url = ngrok.connect(5000, domain="your-custom-name.ngrok.app")
```

### Option B: Use a Fixed URL Service

- **localtonet**: https://localtonet.com (free, persistent URLs)
- **serveo**: `ssh -R 80:localhost:5000 serveo.net` (requires SSH)

### Option C: Update URL Manually

Each time you restart Colab, just update the API URL in the frontend.

---

## Troubleshooting

### Backend Issues

**Problem**: "Module not found"
- **Solution**: Make sure you uploaded `krr1.py` to Colab

**Problem**: "Models not loading"
- **Solution**: First run takes 2-3 minutes to download models. Wait patiently.

**Problem**: ngrok URL not working
- **Solution**: Make sure the Flask app is running. Check Colab output for errors.

### Frontend Issues

**Problem**: CORS errors
- **Solution**: Make sure `flask-cors` is installed and `CORS(app)` is in `colab_backend.py`

**Problem**: "API URL not configured"
- **Solution**: Click "Configure" button and enter your Colab ngrok URL

**Problem**: Connection timeout
- **Solution**: 
  - Check if Colab session is still active (it times out after ~90 min of inactivity)
  - Restart Colab and update the ngrok URL

---

## Important Notes

### Colab Limitations

- ⚠️ **Sessions timeout** after ~90 minutes of inactivity
- ⚠️ **ngrok URLs change** when you restart (unless you use paid ngrok)
- ⚠️ **Resource limits**: Free Colab has usage limits (but generous)

### Keeping It Running

1. Keep the Colab tab open
2. Click "Runtime → Change runtime type → Hardware accelerator: None" (uses less resources)
3. Consider upgrading to Colab Pro ($10/mo) for longer sessions

### Security

- 🔒 Your ngrok URL is public - anyone with the URL can use your API
- 🔒 Consider adding API authentication if sensitive
- 🔒 GitHub Pages sites are public - don't put secrets in code

---

## Quick Start Checklist

- [ ] Create Google Colab notebook
- [ ] Install packages (`flask`, `flask-ngrok`, etc.)
- [ ] Upload `krr1.py` and `colab_backend.py`
- [ ] Run backend and copy ngrok URL
- [ ] Create GitHub repository (public)
- [ ] Upload frontend files (`index.html`, `static/style.css`, `static/script_github.js`)
- [ ] Enable GitHub Pages
- [ ] Configure API URL in frontend
- [ ] Test the application

---

## Cost Summary

| Service | Cost | Notes |
|---------|------|-------|
| GitHub Pages | **FREE** | Unlimited bandwidth, custom domains supported |
| Google Colab | **FREE** | 12GB RAM, GPU available, usage limits apply |
| ngrok | **FREE** | URLs change on restart, paid plans for fixed URLs |
| **Total** | **$0/month** | Completely free! |

---

## Next Steps

- Add authentication to your API
- Set up a custom domain for GitHub Pages
- Use Colab Pro for longer sessions
- Add monitoring/analytics

Enjoy your free deployment! 🚀


