# Kisan Sahayak - Farmer Scheme Awareness Backend

Django REST API backend for the Farmer Scheme Awareness application.

## Features

- **Schemes API**: Government schemes for farmers with filtering by category
- **Market Rates API**: Real-time market prices and MSP for agricultural commodities
- **Notifications API**: Latest updates and announcements
- **Eligibility Checker API**: Check which schemes a farmer is eligible for
- **States API**: List of Indian states for eligibility form

## Tech Stack

- Django 4.2+
- Django REST Framework
- MySQL Database
- CORS Headers for cross-origin requests

## Prerequisites

- Python 3.8+
- MySQL 8.0+
- pip

## Installation

1. **Create a virtual environment:**
   
```
bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   
```

2. **Install dependencies:**
   
```
bash
   pip install -r requirements.txt
   
```

3. **Configure database:**
   
   Create a MySQL database:
   
```
sql
   CREATE DATABASE farmer_scheme_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   
```
   
   Update `.env` file with your database credentials:
   
```
   DB_NAME=farmer_scheme_db
   DB_USER=root
   DB_PASSWORD=your-password
   DB_HOST=localhost
   DB_PORT=3306
   
```

4. **Run migrations:**
   
```
bash
   python manage.py migrate
   
```

5. **Seed initial data:**
   
```
bash
   python manage.py seeddata
   
```

6. **Create superuser (optional):**
   
```
bash
   python manage.py createsuperuser
   
```

7. **Run development server:**
   
```
bash
   python manage.py runserver
   
```

The API will be available at `http://localhost:8000/api/`

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/schemes/` | GET, POST | List all schemes |
| `/api/schemes/<id>/` | GET | Get scheme details |
| `/api/schemes/search/?q=<query>` | GET | Search schemes |
| `/api/market-rates/` | GET, POST | List market rates |
| `/api/notifications/` | GET, POST | List notifications |
| `/api/notifications/<id>/read/` | POST | Mark notification as read |
| `/api/states/` | GET | List states |
| `/api/eligibility/check/` | POST | Check eligibility |

### Query Parameters

- `lang`: Language code (`en` or `hi`) for localized responses
- `category`: Filter schemes by category (pm-kisan, crop-insurance, farm-loans, subsidies, storage, marketing)

### Example Requests

```
bash
# Get all schemes
curl http://localhost:8000/api/schemes/

# Get schemes in Hindi
curl http://localhost:8000/api/schemes/?lang=hi

# Filter by category
curl http://localhost:8000/api/schemes/?category=pm-kisan

# Check eligibility
curl -X POST http://localhost:8000/api/eligibility/check/ \
  -H "Content-Type: application/json" \
  -d '{
    "state": "up",
    "category": "general",
    "land": 2.5,
    "income": 200000,
    "farmerType": "small",
    "womanFarmer": false,
    "bplCard": true
  }'
```

## Admin Panel

Access the admin panel at `http://localhost:8000/admin/`

## Frontend Integration

To connect the frontend (index.html) to this backend:

1. Update the JavaScript in index.html to fetch from API endpoints
2. The API base URL should be `http://localhost:8000/api/`

## Project Structure

```
farmer-scheme-app/
├── manage.py
├── requirements.txt
├── .env
├── farmer_scheme/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── api/
│   ├── __init__.py
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   ├── views.py
│   └── management/
│       └── commands/
│           └── seeddata.py
└── index.html (frontend)
```

## License

This project is for educational purposes.
