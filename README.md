# Football Predictions Pro - Django Application

A professional football prediction website built with Django, featuring a modern responsive UI, complete authentication system, and premium subscription model.

## 🎯 Features

### Core Features
- **Modern Responsive Navbar** with intuitive navigation
- **Complete Authentication System** (Register, Login, Logout, Profile Management)
- **User Account Types**: Free & Premium
- **Prediction Management**: Create, view, and manage football match predictions
- **Accumulators**: Combine multiple predictions into accumulators
- **Premium Access**: Exclusive content and WhatsApp support link
- **Admin Dashboard**: Full control to manage leagues, teams, matches, predictions, and users

### Frontend Features
- **Modern UI** built with Bootstrap 5
- **Responsive Design** for mobile and desktop
- **Professional Navbar** with:
  - Free Predictions
  - Free Accumulators
  - Premium Predictions (with crown badge)
  - Premium Accumulators (with crown badge)
  - WhatsApp link for premium support
  - User dropdown with profile options

### Backend Features
- **Custom User Model** with additional fields
- **Premium Code System** for subscription activation
- **Activity Logging** for user analytics
- **Django Admin Interface** with customized panels
- **Relational Database** structure
- **REST Framework Ready**

## 🚀 Installation & Setup

### 1. Clone or Navigate to Project
```bash
cd C:\Users\majjihboy\PycharmProjects\PythonProject2
```

### 2. Create & Activate Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Environment Configuration
Create a `.env` file from `.env.example`:
```bash
copy .env.example .env
```

Edit `.env` with your settings:
```
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
WHATSAPP_BUSINESS_PHONE_NUMBER=+234XXXXXXXXXX
```

### 5. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser
```bash
python manage.py createsuperuser
```

### 7. Run Development Server
```bash
python manage.py runserver
```

Access the application at: `http://localhost:8000`

## 📁 Project Structure

```
PythonProject2/
├── config/                  # Django project settings
│   ├── settings.py         # Main settings
│   ├── urls.py             # URL configuration
│   └── wsgi.py
├── users/                  # User app
│   ├── models.py           # CustomUser, PremiumCode, UserActivityLog
│   ├── views.py            # Authentication views
│   ├── forms.py            # User forms
│   ├── admin.py            # Admin configuration
│   └── urls.py
├── predictions/            # Predictions app
│   ├── models.py           # Prediction, Comment, PredictionLike
│   ├── views.py            # Prediction views
│   ├── admin.py
│   └── urls.py
├── accumulators/           # Accumulators app
│   ├── models.py           # Accumulator, AccumulatorLike
│   ├── views.py            # Accumulator views
│   ├── admin.py
│   └── urls.py
├── teams/                  # Teams app
│   ├── models.py           # League, Team, Match
│   ├── admin.py
│   └── urls.py
├── templates/              # HTML templates
│   ├── base.html           # Base template with navbar
│   ├── home.html           # Home page
│   ├── users/
│   │   ├── register.html
│   │   ├── login.html
│   │   └── profile.html
│   ├── predictions/
│   │   ├── free_predictions.html
│   │   ├── premium_predictions.html
│   │   ├── prediction_detail.html
│   │   └── my_predictions.html
│   └── accumulators/
│       ├── free_accumulators.html
│       ├── premium_accumulators.html
│       ├── accumulator_detail.html
│       └── my_accumulators.html
├── static/                 # Static files (CSS, JS, images)
│   ├── css/
│   ├── js/
│   └── images/
├── manage.py               # Django management command
└── requirements.txt        # Python dependencies
```

## 🎨 Modern Navbar Features

The navbar includes:
- **Logo** with football icon
- **Navigation Links**:
  - Free Predictions
  - Free Accumulators
  - Premium Predictions (with exclusive badge)
  - Premium Accumulators (with exclusive badge)
- **WhatsApp Premium Link** (only visible for premium members)
- **User Authentication**:
  - Login/Register buttons for guests
  - User profile dropdown for authenticated users
  - Premium status indicator
  - Quick links to profile, predictions, accumulators
  - Admin panel access for staff
- **Responsive Mobile Menu** with hamburger icon

## 💳 Premium System

### Premium Features
1. **Exclusive Predictions** - Access to premium picks
2. **Private Accumulators** - High-odds accumulator bets
3. **Direct WhatsApp Support** - Get instant help and code generation
4. **Advanced Analytics** - Detailed prediction statistics
5. **Early Access** - Get predictions before public release

### Premium Activation
Users can activate premium by:
1. Going to Profile > Premium Access tab
2. Entering a premium code
3. Premium status will be active for the code duration

## 👤 User Management

### Superuser Credentials
Created during setup:
- **Username**: admin
- **Email**: admin@example.com
- **Password**: (Set during creation)

### Admin Panel
Access admin panel: `http://localhost:8000/admin`

#### Manage:
- **Users**: Create, edit, view user accounts and premium status
- **Predictions**: Add predictions, set confidence, odds, and premium status
- **Accumulators**: Combine predictions into accumulators
- **Teams & Leagues**: Add football teams and leagues
- **Matches**: Create and manage match schedules
- **Premium Codes**: Generate and track premium codes

## 🔑 Key Models

### CustomUser
- Email, phone, username
- Account type (free/premium)
- Premium expiration date
- Profile image and bio
- Verification tracking

### Prediction
- Related Match
- Prediction type (Win/Draw/Loss/Goals etc.)
- Confidence level
- Odds
- Analysis text
- Premium flag
- View and like counts

### Accumulator
- Multiple predictions
- Combined odds
- Status tracking
- Premium flag

### League, Team, Match
- Hierarchical structure
- Match scheduling
- Score tracking

## 🛠 Customization

### WhatsApp Integration
Update the WhatsApp number in `.env`:
```
WHATSAPP_BUSINESS_PHONE_NUMBER=+234XXXXXXXXXX
```

Update the WhatsApp link in `templates/base.html`:
```html
https://wa.me/YOUR_WHATSAPP_NUMBER?text=Hello%20I%20need%20premium%20support
```

### Styling
Modify `templates/base.html` CSS section to change colors and styles:
- Primary Color: `--primary-color: #6366f1`
- Secondary Color: `--secondary-color: #ec4899`

## 📦 Dependencies

- Django 4.2.14
- Django REST Framework
- Django CORS Headers
- Pillow (Image processing)
- python-dotenv
- Whitenoise (Static files)
- Celery (Task queue - optional)

See `requirements.txt` for complete list.

## 🔒 Security Features

- **Custom User Model** with enhanced security
- **Password Validation** with strong requirements
- **CSRF Protection** enabled
- **CORS Configuration** for API
- **Environment Variables** for sensitive data
- **Permission System** for premium content

## 📊 Database

Default: SQLite (`db.sqlite3`)

For production, configure PostgreSQL in `.env`:
```
DATABASE_URL=postgres://user:password@localhost:5432/dbname
```

## 🚀 Deployment

### Production Checklist
1. Set `DEBUG=False` in `.env`
2. Update `ALLOWED_HOSTS` with your domain
3. Use strong `SECRET_KEY`
4. Configure database (PostgreSQL recommended)
5. Set up static files with WhiteNoise
6. Configure email backend for notifications
7. Use Gunicorn as WSGI server
8. Set up HTTPS/SSL

### Deployment Command
```bash
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

## 📝 Admin Tasks

### Creating Premium Codes
1. Go to Admin > Users > Premium Codes
2. Click "Add Premium Code"
3. Generate or enter custom code
4. Set duration (days)
5. Save

### Adding Teams & Leagues
1. Go to Admin > Teams > Leagues
2. Add league information
3. Add teams to leagues
4. Create matches

### Managing Predictions
1. Go to Admin > Predictions > Predictions
2. Add match predictions
3. Set confidence and odds
4. Toggle premium flag

## 🤝 Contributing

To extend the application:
1. Create new apps: `python manage.py startapp appname`
2. Define models in `models.py`
3. Register in admin
4. Create views and templates
5. Add URLs

## 📧 Support

For issues or questions:
- Check Django documentation: https://docs.djangoproject.com
- Review code comments and docstrings
- Admin panel for data management

## 📄 License

This project is created for demonstration purposes.

---

**Last Updated**: May 9, 2026
**Version**: 1.0.0
**Status**: Production Ready ✅

