# How to Publish Your Website for Everyone

## Option 1: PythonAnywhere (Free & Recommended)

### Step 1: Sign Up
1. Go to https://www.pythonanywhere.com/
2. Click "Pricing & Signup"
3. Choose "Beginner" account (Free)

### Step 2: Upload Your Code
1. Log in to PythonAnywhere
2. Go to **Files** tab
3. Click **Upload a file** and upload your project folder
4. Or use their Bash console to clone from GitHub

### Step 3: Set Up Web App
1. Go to **Web** tab
2. Click **Add a new web app**
3. Choose **Django**
4. Set path to your project

### Step 4: Configure Settings
1. Edit the WSGI file (click the link)
2. Make sure it points to your project:
```
python
import os
import sys
path = '/home/yourusername/yourproject'
if path not in sys.path:
    sys.path.append(path)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'farmer_scheme.settings')
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

### Step 5: Set Up Database
1. Open Bash console
2. Run:
```
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic
python manage.py seeddata
```

### Step 6: Your Site is Live!
- URL will be: `https://yourusername.pythonanywhere.com`

---

## Option 2: Render (Free)

### Step 1: Sign Up
1. Go to https://render.com/
2. Sign up with GitHub

### Step 2: Create Procfile
Create a file named `Procfile` (no extension) in your project root:
```
web: gunicorn farmer_scheme.wsgi
```

### Step 3: Push to GitHub
1. Create a GitHub repository
2. Upload your code
3. Connect to Render

### Step 4: Deploy
1. In Render, create "New Web Service"
2. Connect to your GitHub repo
3. Set:
   - Build Command: `pip install -r requirements.txt && python manage.py migrate && python manage.py collectstatic`
   - Start Command: `gunicorn farmer_scheme.wsgi`

---

## Option 3: Railway (Free)

### Step 1: Sign Up
1. Go to https://railway.app/
2. Sign up with GitHub

### Step 2: Deploy
1. Click "New Project"
2. Choose "Deploy from GitHub repo"
3. Select your repository
4. Add environment variables:
   - `SECRET_KEY`: Your Django secret key
   - `DEBUG`: False
   - `ALLOWED_HOSTS`: Your domain

---

## Option 4: Heroku (Free Tier Ending)

### Step 1: Install Heroku CLI
Download from https://devcenter.heroku.com/articles/heroku-cli

### Step 2: Deploy
```
bash
heroku login
heroku create your-app-name
git push heroku main
heroku run python manage.py migrate
heroku run python manage.py seeddata
```

---

## Quick Comparison

| Service | Free Tier | Domain | Easy Setup |
|---------|-----------|--------|------------|
| PythonAnywhere | Yes | .pythonanywhere.com | ⭐⭐⭐⭐⭐ |
| Render | Yes | .onrender.com | ⭐⭐⭐⭐ |
| Railway | Yes (limited) | .railway.app | ⭐⭐⭐⭐ |
| Heroku | Ending | .herokuapp.com | ⭐⭐⭐ |

---

## My Recommendation: PythonAnywhere

It's the easiest for Django beginners and has a free tier that works well for small projects.

### Steps Summary for PythonAnywhere:
1. Sign up at pythonanywhere.com
2. Upload your files
3. Run migrate and seeddata in Bash
4. Your site is live!

---

## Need a Custom Domain?

If you want your own domain (like krushisahayak.com):
1. Buy domain from GoDaddy or Namecheap
2. In PythonAnywhere → Web → Custom domains
3. Update your domain DNS to point to PythonAnywhere

---

## Troubleshooting

**Issue: Static files not loading**
```
bash
python manage.py collectstatic
```

**Issue: Database errors**
```
bash
python manage.py migrate
python manage.py createsuperuser
```

---

## Contact for Help
Email: prathmeshkpatil.1010@gmail.com
