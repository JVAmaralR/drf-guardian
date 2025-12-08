# 🛡️ DRF Guardian

Complete authentication solution for Django REST Framework with JWT tokens.

[![Python](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/)
[![Django](https://img.shields.io/badge/django-4.0%2B-green)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

---

## 🚀 Installation

```bash
pip install drf-guardian
```

> **Note:** Currently in alpha development. Not yet published to PyPI.

---

## ⚙️ Setup

```python
# settings.py
INSTALLED_APPS = [
    'rest_framework',
    'rest_framework_simplejwt',
    'drf_guardian',
]

# urls.py
urlpatterns = [
    path('api/auth/', include('drf_guardian.urls')),
]
```

Run migrations:
```bash
python manage.py migrate
```

---

## 📚 Usage

### Register (Available ✅)

```bash
POST /api/auth/register/
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "yourpassword",
  "password_confirm": "yourpassword"
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "email": "user@example.com"
}
```

**Error Response (400 Bad Request):**
```json
{
  "email": ["A user with this email already exists."],
  "password": ["This password is too short."]
}
```

---

### Login (Coming Soon 🚧)

```bash
POST /api/auth/login/
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "yourpassword"
}
```

---

### Refresh Token (Coming Soon 🚧)

```bash
POST /api/auth/refresh/
Content-Type: application/json

{
  "refresh": "eyJ0eXAiOiJKV1QiLCJh..."
}
```

---

## ⚙️ Configuration (Optional)

```python
# settings.py
DRF_GUARDIAN = {
    'LOGIN_FIELD': 'email',          # default: 'email'
    'PASSWORD_FIELD': 'password',    # default: 'password'
    'MIN_PASSWORD_LENGTH': 8,        # default: 8
    'ACCESS_TOKEN_LIFETIME': 15,     # minutes, default: 15
    'REFRESH_TOKEN_LIFETIME': 7,     # days, default: 7
}
```

### Custom User Model Support

DRF Guardian works with any Django user model. Just configure the field you want to use for login:

```python
# Example with username
DRF_GUARDIAN = {
    'LOGIN_FIELD': 'username',
}

# Example with custom field (CPF, phone, etc)
DRF_GUARDIAN = {
    'LOGIN_FIELD': 'cpf',
}
```

---

## 🗺️ Roadmap

### Phase 1: Core Authentication (Current)
- [x] User registration with validation
- [x] Dynamic field configuration
- [x] Support for any User model
- [ ] JWT login system
- [ ] Token refresh endpoint

### Phase 2: Password Management
- [ ] Password reset request
- [ ] Email with reset token
- [ ] Password reset confirmation

### Phase 3: Social Authentication
- [ ] Google OAuth
- [ ] Facebook OAuth
- [ ] GitHub OAuth

---

## 🧪 Development

### Setup Development Environment

```bash
# Clone the repository
git clone https://github.com/JVAmaralR/drf-guardian.git
cd drf-guardian

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install in editable mode
pip install -e .
```

### Running Example Project

```bash
cd example_project

# Run migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Run server
python manage.py runserver
```

### Testing the API

```bash
# Register a new user
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpassword123",
    "password_confirm": "testpassword123"
  }'
```

---

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

---

## 👤 Author

**João Amaral**
- GitHub: [@JVAmaralR](https://github.com/JVAmaralR)
- Email: jaumdevfac@gmail.com
- Project: [drf-guardian](https://github.com/JVAmaralR/drf-guardian)

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

**Status:** Alpha (v0.1.0) - In Active Development

**Last Updated:** December 2025