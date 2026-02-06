# Expense Tracker API

A comprehensive Django REST API for personal expense tracking with budget management, categories, and detailed analytics. Built with Django REST Framework and JWT authentication.

## 🎯 Features

- **User Management**
  - User registration with email OTP verification
  - JWT-based authentication (access & refresh tokens)
  - User profile management with profile images
  - Secure password reset functionality

- **Expense Tracking**
  - Create, read, update, and delete expenses
  - Categorize expenses with custom categories
  - Search and filter expenses by date range, category, and keywords
  - Pagination support for large datasets
  - Detailed expense notes and metadata

- **Budget Management**
  - Create and manage budget categories
  - Set monthly budget limits
  - Track budget vs. actual expenses
  - Budget utilization analytics
  - Multiple category support

- **User Settings**
  - Configurable currency preferences
  - Monthly budget limit settings
  - Personal customization options

- **Dashboard Analytics**
  - Comprehensive spending summary
  - Expense breakdown by category
  - Budget tracking and status
  - Monthly and custom date range reporting
  - Visual analytics ready data format

- **Admin Interface**
  - Enhanced Jazzmin admin dashboard
  - User management
  - Expense and budget administration

## 🛠️ Technology Stack

- **Backend Framework**: Django 5.0
- **API**: Django REST Framework (DRF)
- **Authentication**: JWT (djangorestframework-simplejwt)
- **Database**: SQLite (development)
- **Admin Dashboard**: Jazzmin
- **Email**: Django Email Backend
- **CORS**: django-cors-headers

## 📁 Project Structure

```
proj_expense_track/
├── account/                 # User authentication & profile management
│   ├── models.py           # User model, EmailOTP model
│   ├── views.py            # Registration, login, profile endpoints
│   ├── serializers.py      # User serializers
│   ├── urls.py            # Account endpoints
│   └── migrations/
│
├── api_expenses/            # Expense management
│   ├── models.py           # Expense model
│   ├── views.py            # CRUD operations, filtering, search
│   ├── serializers.py      # Expense serializers
│   ├── urls.py            # Expense endpoints
│   ├── management/         # Custom management commands
│   │   └── commands/
│   │       └── seed_expenses.py  # Sample data generator
│   └── migrations/
│
├── api_budgets/             # Budget management
│   ├── models.py           # Budget & BudgetCategory models
│   ├── views.py            # CRUD operations for budgets
│   ├── serializers.py      # Budget serializers
│   ├── urls.py            # Budget endpoints
│   └── migrations/
│
├── dashboard/               # Analytics & reporting
│   ├── models.py           # Dashboard models
│   ├── views.py            # Summary, analytics endpoints
│   ├── urls.py            # Dashboard endpoints
│   └── migrations/
│
├── usersettings/            # User preferences
│   ├── models.py           # UserSettings model
│   ├── views.py            # Settings management
│   ├── serializers.py      # Settings serializers
│   ├── urls.py            # Settings endpoints
│   └── migrations/
│
├── proj_expense_track/      # Project configuration
│   ├── settings.py         # Django settings
│   ├── urls.py            # URL routing
│   ├── asgi.py            # ASGI config
│   └── wsgi.py            # WSGI config
│
├── media/                   # User uploads (profile images)
├── db.sqlite3              # Development database
├── manage.py               # Django management script
└── README.md              # This file
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- pip
- virtualenv (recommended)

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/expense-tracker-api.git
cd expense-tracker-api
```

### Step 2: Create Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install django==5.0
pip install djangorestframework
pip install djangorestframework-simplejwt
pip install django-jazzmin
pip install django-cors-headers
pip install python-dotenv
pip install pillow  # For image handling
```

Or use requirements.txt (if available):
```bash
pip install -r requirements.txt
```

### Step 4: Create Environment Variables
Create a `.env` file in the root directory:
```env
DJANGO_SECRET_KEY=your-super-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Email Configuration (for OTP)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-password

# Database (optional, defaults to SQLite)
DATABASE_URL=sqlite:///db.sqlite3
```

### Step 5: Run Migrations
```bash
python manage.py migrate
```

### Step 6: Create Superuser (for admin access)
```bash
python manage.py createsuperuser
```

### Step 7: Load Sample Data (Optional)
```bash
python manage.py seed_expenses
```

### Step 8: Run Development Server
```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000`

Admin panel: `http://localhost:8000/admin`

## 📚 API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/account/register/` | Register new user |
| POST | `/api/account/verify-otp/` | Verify email OTP |
| POST | `/api/account/login/` | Login user |
| POST | `/api/account/token/refresh/` | Refresh JWT token |
| POST | `/api/account/reset-password-email/` | Request password reset |
| POST | `/api/account/reset-password/` | Reset password with OTP |
| GET | `/api/account/profile/` | Get user profile |
| PUT | `/api/account/profile/` | Update user profile |

### Expenses

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/expenses/create/` | Create new expense |
| GET | `/api/expenses/list/` | List all expenses (paginated, searchable) |
| GET | `/api/expenses/<id>/` | Get expense details |
| PUT | `/api/expenses/<id>/` | Update expense |
| DELETE | `/api/expenses/<id>/` | Delete expense |

**Query Parameters for listing:**
- `search` - Search in notes
- `category` - Filter by category ID
- `from` - Start date (YYYY-MM-DD)
- `to` - End date (YYYY-MM-DD)
- `page` - Page number

### Budgets & Categories

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/budgets/categories/create/` | Create budget category |
| GET | `/api/budgets/categories/list/` | List all categories |
| PUT | `/api/budgets/categories/<id>/` | Update category |
| DELETE | `/api/budgets/categories/<id>/` | Delete category |
| POST | `/api/budgets/create/` | Create budget |
| GET | `/api/budgets/list/` | List all budgets |
| PUT | `/api/budgets/<id>/` | Update budget |
| DELETE | `/api/budgets/<id>/` | Delete budget |

### Dashboard

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/dashboard/summary/` | Get dashboard summary & analytics |

**Query Parameters:**
- `month` - Monthly view (YYYY-MM)
- `from` - Custom start date (YYYY-MM-DD)
- `to` - Custom end date (YYYY-MM-DD)

### User Settings

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/usersettings/` | Get user settings |
| PUT | `/api/usersettings/update/` | Update user settings |

## 🗄️ Database Models

### User
- Extended from Django's AbstractUser
- Fields: email, is_email_verified, profile_image

### EmailOTP
- Used for registration and password reset verification
- Fields: user, otp, purpose, created_at, is_used
- OTP expires after 7 days

### Expense
- Fields: user, category, amount, notes, date, created_at
- Ordered by date (newest first)

### BudgetCategory
- User-specific custom categories
- Fields: user, name, created_at
- Unique per user

### Budget
- Monthly budget tracking
- Fields: user, category, month, amount, created_at
- Unique combination: user + category + month

### UserSettings
- User preferences and limits
- Fields: user, currency, monthly_budget_limit, created_at, updated_at

## 🔐 Authentication

The API uses JWT (JSON Web Tokens) for authentication.

### Getting Started with JWT

1. **Register a user**
   ```bash
   POST /api/account/register/
   {
     "email": "user@example.com",
     "username": "username",
     "password": "securepassword"
   }
   ```

2. **Verify OTP** (check email for OTP)
   ```bash
   POST /api/account/verify-otp/
   {
     "email": "user@example.com",
     "otp": "123456"
   }
   ```

3. **Login**
   ```bash
   POST /api/account/login/
   {
     "email": "user@example.com",
     "password": "securepassword"
   }
   ```

4. **Use the token**
   ```
   Authorization: Bearer <access_token>
   ```

5. **Refresh token** (when access token expires)
   ```bash
   POST /api/account/token/refresh/
   {
     "refresh": "<refresh_token>"
   }
   ```

## 📊 Usage Examples

### Creating an Expense

```bash
curl -X POST http://localhost:8000/api/expenses/create/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "category": 1,
    "amount": "50.00",
    "notes": "Lunch with team",
    "date": "2026-02-06"
  }'
```

### Listing Expenses with Filters

```bash
# List all expenses for current month
curl -X GET "http://localhost:8000/api/expenses/list/?from=2026-02-01&to=2026-02-28" \
  -H "Authorization: Bearer <token>"

# Search expenses
curl -X GET "http://localhost:8000/api/expenses/list/?search=lunch&category=1" \
  -H "Authorization: Bearer <token>"
```

### Getting Dashboard Summary

```bash
# Current month summary
curl -X GET "http://localhost:8000/api/dashboard/summary/" \
  -H "Authorization: Bearer <token>"

# Custom date range
curl -X GET "http://localhost:8000/api/dashboard/summary/?from=2026-01-01&to=2026-02-28" \
  -H "Authorization: Bearer <token>"
```

### Creating a Budget

```bash
curl -X POST http://localhost:8000/api/budgets/create/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "category": 1,
    "month": "2026-02-01",
    "amount": "500.00"
  }'
```

## 🧪 Testing

### Using Postman

A Postman collection is provided: `Expense Tracker API2.postman_collection.json`

1. Import the collection into Postman
2. Set up environment variables with your token
3. Test all endpoints

### Running Django Tests

```bash
python manage.py test
```

## 🔧 Configuration

### Email Configuration

Update in `.env`:
```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### CORS Configuration

Update `settings.py` to allow frontend origins:
```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:8000",
]
```

### JWT Expiry Settings

Update in `settings.py`:
```python
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(hours=1),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    ...
}
```

## 🚀 Deployment

### Using Gunicorn (production)

```bash
pip install gunicorn
gunicorn proj_expense_track.wsgi --bind 0.0.0.0:8000
```

### Environment Variables for Production

```env
DEBUG=False
SECRET_KEY=your-production-secret-key
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://user:password@localhost/dbname
```

### Database Migration for Production

```bash
python manage.py migrate --no-input
python manage.py collectstatic --no-input
```

## 📝 API Response Format

### Success Response
```json
{
  "message": "Operation successful",
  "data": {
    "id": 1,
    "field": "value"
  }
}
```

### Error Response
```json
{
  "error": "Error message",
  "message": "User-friendly message"
}
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙋 Support

For support, email your-email@example.com or open an issue in the GitHub repository.

## 🔗 Related Links

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [JWT Authentication](https://django-rest-framework-simplejwt.readthedocs.io/)
- [Jazzmin Admin](https://django-jazzmin.readthedocs.io/)

## 📈 Future Enhancements

- [ ] Add recurring expenses
- [ ] Implement expense categorization AI
- [ ] Add data export (CSV, PDF)
- [ ] Multi-currency support with conversion
- [ ] Mobile app integration
- [ ] Advanced analytics and reporting
- [ ] Budget alerts and notifications
- [ ] Social sharing features
- [ ] Database migration to PostgreSQL
- [ ] Docker containerization

---

**Last Updated**: February 2026
**Version**: 1.0.0
