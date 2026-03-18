# Krushi Sahayak - Setup & Access Instructions

## 🚀 Quick Start Guide

### Step 1: Install Dependencies
First, make sure you have Python installed, then install the required packages:

```
bash
# Navigate to your project folder
cd c:/Users/Prath/Desktop/farmer-scheme-app/black box

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Setup Database
```
bash
# Create database migrations
python manage.py makemigrations

# Apply database changes
python manage.py migrate

# (Optional) Load sample data
python manage.py seeddata
```

### Step 3: Run the Server

#### Option A: Laptop Only (Local Access)
```
bash
python manage.py runserver
```
- Open browser: **http://localhost:8000**

#### Option B: Laptop + Mobile (Same Network)
```
bash
python manage.py runserver 0.0.0.0:8000
```
This allows other devices on your network to access the app.

---

## 📱 How to Access on Different Devices

### 🖥️ On Laptop/Desktop
1. Start the server: `python manage.py runserver 0.0.0.0:8000`
2. Open any web browser (Chrome, Firefox, Edge)
3. Go to: **http://localhost:8000** OR **http://127.0.0.1:8000**

### 📱 On Mobile Phone (Android/iOS)

#### Method 1: Same WiFi Network (Recommended)
1. Make sure your laptop and phone are connected to the **same WiFi network**
2. Find your laptop's IP address:
   - **Windows**: Open Command Prompt → type `ipconfig` → look for "IPv4 Address" (e.g., `192.168.1.100`)
3. On your phone, open browser and go to:
   
```
   http://YOUR_LAPTOP_IP:8000
   
```
   Example: `http://192.168.1.100:8000`

4. **Troubleshooting**: If it doesn't work, check your firewall settings.

#### Method 2: Using USB Debugging (Android)
1. Connect phone via USB
2. Enable USB debugging in phone developer options
3. Use Chrome inspect to view the site

#### Method 3: Using ngrok (For testing outside network)
```
bash
# Install ngrok
pip install pyngrok

# Run server
python manage.py runserver

# In another terminal
ngrok http 8000
```
- Copy the ngrok URL and open it on any device (even outside your network)

---

## 🔧 Troubleshooting

### Issue: Server not starting
```
bash
# Kill any process using port 8000
netstat -ano | findstr :8000
taskkill /PID <PROCESS_ID> /F

# Then try again
python manage.py runserver 0.0.0.0:8000
```

### Issue: Mobile can't connect
1. **Check firewall**: Windows Firewall might be blocking
   - Go to Windows Security → Firewall → Allow an app
   - Add Python to allowed apps
   
2. **Verify IP**: Make sure you're using the correct IP address
   
```
bash
   ipconfig
   
```

### Issue: Database error
```
bash
# Delete old database and create fresh
del db.sqlite3
python manage.py migrate
python manage.py seeddata
```

---

## 🌐 Production Deployment (Optional)

### Using PythonAnywhere (Free)
1. Sign up at pythonanywhere.com
2. Upload your code
3. Configure WSGI file
4. Your site will be live at: `yourusername.pythonanywhere.com`

### Using Heroku
1. Create Procfile: `web: gunicorn farmer_scheme.wsgi`
2. Deploy using Heroku CLI

---

## 📋 Summary of Commands

| Task | Command |
|------|---------|
| Start server (local) | `python manage.py runserver` |
| Start server (network) | `python manage.py runserver 0.0.0.0:8000` |
| Find IP address | `ipconfig` (Windows) / `ifconfig` (Mac/Linux) |
| Create migrations | `python manage.py makemigrations` |
| Apply migrations | `python manage.py migrate` |
| Load sample data | `python manage.py seeddata` |

---

## ✅ Final Checklist

- [ ] Dependencies installed
- [ ] Database migrated
- [ ] Server running
- [ ] Can access on laptop (http://localhost:8000)
- [ ] Can access on mobile (same WiFi + IP address)

---

**Need Help?** Contact: prathmeshkpatil.1010@gmail.com
