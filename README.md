# PropFinder India - Django Real Estate Portal

A full-featured real estate portal inspired by 99acres, MagicBricks & NoBroker — with extra AI-powered tools.

## Features
- **Property Listings**: Buy, Rent, Lease with photos
- **Advanced Search & Filter**: City, locality, type, price, BHK, furnishing
- **AI Price Predictor**: ML-based estimated price range
- **Investment Calculator**: ROI, EMI, future value calculator
- **Neighbourhood Analytics**: Schools, hospitals, safety scores
- **Messaging System**: Buyer-Seller direct chat
- **Saved Properties**: Wishlist/favourites
- **Reviews & Ratings**: Property reviews
- **User Roles**: Buyer, Seller, Broker accounts
- **Admin Panel**: Full property & user management

## Setup Instructions

### 1. Clone / Extract project
```bash
cd realestate_portal
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run migrations
```bash
python manage.py migrate
```

### 5. Create admin user
```bash
python manage.py createsuperuser
```

### 6. Run server
```bash
python manage.py runserver
```

### 7. Open browser
- Website: http://127.0.0.1:8000/
- Admin Panel: http://127.0.0.1:8000/admin/
  - Username: admin | Password: admin123

## Switch to MySQL
In settings.py, replace DATABASES with:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'realestate_db',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```
Then: `pip install mysqlclient`

## Tech Stack
- Backend: Python Django 4.2
- Database: SQLite (dev) / MySQL (production)
- Frontend: Bootstrap 5, Font Awesome
- ML: Scikit-learn, NumPy, Pandas
- Auth: Django Custom User Model
