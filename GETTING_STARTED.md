# Football Predictions Pro - Deployment & Getting Started Guide

## 🚀 Quick Start (5 Minutes)

### For Windows Users (PowerShell)

```powershell
# 1. Navigate to project
cd C:\Users\majjihboy\PycharmProjects\PythonProject2

# 2. Activate virtual environment
.\venv\Scripts\Activate.ps1

# 3. Run quickstart script
.\quickstart.ps1
```

## 📋 Manual Setup Steps

### Step 1: Prepare Environment
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# Or (Windows Command Prompt)
venv\Scripts\activate.bat
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment
```bash
# Copy example env file
copy .env.example .env

# Edit .env with your settings:
# - Update WHATSAPP_BUSINESS_PHONE_NUMBER
# - Change SECRET_KEY for production
```

### Step 4: Database Setup
```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create admin account
python manage.py createsuperuser
# Username: admin
# Email: admin@example.com
# Password: (choose a secure password)
```

### Step 5: Run Development Server
```bash
python manage.py runserver
```

**Access the application:**
- Website: http://localhost:8000
- Admin: http://localhost:8000/admin
- API: http://localhost:8000/api (when implemented)

## 🎯 First Time Setup Tasks

### 1. Login to Admin
```
URL: http://localhost:8000/admin
Username: admin
Password: (what you set)
```

### 2. Add Leagues
1. Go to Admin > Teams > Leagues
2. Click "Add League"
3. Enter league name and country
4. Click Save

Example leagues to add:
- English Premier League (England)
- La Liga (Spain)
- Serie A (Italy)
- Bundesliga (Germany)
- Ligue 1 (France)

### 3. Add Teams
1. Go to Admin > Teams > Teams
2. Click "Add Team"
3. Select league
4. Enter team name, city, stadium
5. Click Save

### 4. Create Matches
1. Go to Admin > Teams > Matches
2. Click "Add Match"
3. Select home/away teams
4. Set scheduled date/time
5. Click Save

### 5. Add Predictions
1. Go to Admin > Predictions > Predictions
2. Click "Add Prediction"
3. Select match
4. Choose prediction type (Win/Draw/Loss/etc)
5. Set confidence level and odds
6. Enter analysis
7. Check "Premium" if needed
8. Click Save

### 6. Create Accumulators
1. Go to Admin > Accumulators > Accumulators
2. Click "Add Accumulator"
3. Enter name and description
4. Select multiple predictions
5. Enter total odds
6. Click Save

### 7. Generate Premium Codes
1. Go to Admin > Users > Premium Codes
2. Click "Add Premium Code"
3. Generate or enter custom code
4. Set duration (days)
5. Click Save

## 👥 Create Test Users

### Via Admin Panel
1. Go to Admin > Users > Users
2. Click "Add User"
3. Create test accounts:
   - testfree@example.com (free user)
   - testpremium@example.com (for testing premium)

### Via Registration Form
1. Visit http://localhost:8000/register
2. Create accounts with various details
3. Test login functionality

## ✨ Test Premium Features

### Activate Premium on Test Account
1. Generate a premium code (see above)
2. Login as test user
3. Go to Profile > Premium Access
4. Enter the premium code
5. Click "Activate"
6. Should see "Premium Active" message

### Test Premium Content Access
1. Visit http://localhost:8000/predictions/premium
2. Non-premium users: see locked message
3. Premium users: see premium predictions

## 🔧 Configuration Options

### Customize WhatsApp Link
Edit in `.env`:
```
WHATSAPP_BUSINESS_PHONE_NUMBER=+234XXXXXXXXXX
```

Update in templates: `templates/base.html`
```html
<!-- Replace with your actual number -->
https://wa.me/+234XXXXXXXXXX?text=Hello%20I%20need%20premium%20support
```

### Change Colors/Styling
Edit in `templates/base.html` - CSS section:
```css
:root {
    --primary-color: #6366f1;      /* Change primary color */
    --secondary-color: #ec4899;    /* Change secondary color */
    --dark-color: #1f2937;         /* Change dark color */
    --light-color: #f3f4f6;        /* Change light color */
}
```

### Enable Debug Mode
In `.env`:
```
DEBUG=False  # Set to False for production
```

## 📱 Test on Mobile

### Using your local machine
```bash
# Find your machine IP
ipconfig

# Start server on all interfaces
python manage.py runserver 0.0.0.0:8000

# On mobile, visit:
http://YOUR_IP_ADDRESS:8000
```

## 🧪 Testing Checklist

- [ ] User registration works
- [ ] User login works
- [ ] Profile page accessible
- [ ] Free predictions visible
- [ ] Free accumulators visible
- [ ] Premium content locked for non-premium
- [ ] Premium code activation works
- [ ] Premium content unlocked after activation
- [ ] WhatsApp link appears for premium users
- [ ] Like/Unlike predictions
- [ ] Search predictions
- [ ] Filter predictions
- [ ] Admin can add teams/leagues
- [ ] Admin can create matches
- [ ] Admin can add predictions
- [ ] Mobile responsive design works

## 🚀 Production Deployment

### Before Going Live

1. **Security Checklist**
   - [ ] Set DEBUG=False
   - [ ] Change SECRET_KEY to strong random value
   - [ ] Update ALLOWED_HOSTS with your domain
   - [ ] Configure HTTPS/SSL
   - [ ] Use strong database passwords
   - [ ] Set CSRF_TRUSTED_ORIGINS

2. **Database**
   - [ ] Switch to PostgreSQL
   - [ ] Configure database connection
   - [ ] Run migrations on production
   - [ ] Setup regular backups

3. **Static Files**
   - [ ] Run `python manage.py collectstatic`
   - [ ] Configure CDN (CloudFront, CloudFlare)
   - [ ] Enable compression

4. **Email Configuration**
   - [ ] Setup email backend (Gmail, SendGrid)
   - [ ] Configure for password reset
   - [ ] Test email sending

5. **Monitoring**
   - [ ] Setup logging
   - [ ] Configure error tracking (Sentry)
   - [ ] Setup performance monitoring
   - [ ] Configure uptime monitoring

### Deployment Commands

Using Gunicorn:
```bash
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

Using Docker:
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]
```

## 📚 File Locations

- **Settings**: `config/settings.py`
- **URLs**: `config/urls.py`
- **Models**: `[app]/models.py`
- **Views**: `[app]/views.py`
- **Templates**: `templates/`
- **Static Files**: `static/`
- **Admin Config**: `[app]/admin.py`

## 🆘 Troubleshooting

### Issue: "No such table: users_customuser"
```bash
# Solution: Run migrations
python manage.py migrate
```

### Issue: Static files not loading
```bash
# Solution: Collect static files
python manage.py collectstatic --noinput
```

### Issue: Can't login to admin
```bash
# Solution: Create new superuser
python manage.py createsuperuser
```

### Issue: Media files not uploading
```bash
# Check permissions
# Ensure media directory exists
mkdir media
```

### Issue: WhatsApp link not working
```bash
# Make sure to replace phone number in:
# 1. .env file (WHATSAPP_BUSINESS_PHONE_NUMBER)
# 2. templates/base.html (all links)
# Use international format: +countrycode
```

## 📞 Support & Resources

- Django Docs: https://docs.djangoproject.com/
- Bootstrap Docs: https://getbootstrap.com/docs/
- Font Awesome: https://fontawesome.com/
- Django REST Framework: https://www.django-rest-framework.org/

## 📝 Common Tasks

### Add New Prediction Type
Edit `predictions/models.py`:
```python
PREDICTION_TYPES = (
    # ... existing types ...
    ('new_type', 'New Type Name'),
)
```

### Add New User Field
1. Edit `users/models.py` - add field to CustomUser
2. Run `python manage.py makemigrations`
3. Run `python manage.py migrate`
4. Update admin in `users/admin.py`
5. Update forms if needed

### Customize Admin Theme
Install django-admin-interface:
```bash
pip install django-admin-interface
```

### Add API Endpoints
DRF is already installed. Create serializers:
```python
# predictions/serializers.py
from rest_framework import serializers
from .models import Prediction

class PredictionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prediction
        fields = '__all__'
```

## ✅ You're Ready!

The Football Predictions Pro application is now fully setup and ready to use. 

Start by:
1. Adding leagues and teams via admin
2. Creating matches
3. Adding predictions
4. Testing user registration and login
5. Testing premium functionality

Happy predictions! 🎉

---

**Last Updated**: May 9, 2026
**Version**: 1.0.0

