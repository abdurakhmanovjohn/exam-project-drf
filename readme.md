# 💰 Money Tracker API (Django REST Framework)

A production-structured financial management backend built with **Django REST Framework**, featuring:

- Custom phone-based authentication
- JWT authorization
- Multi-currency wallet management
- Income & expense tracking
- Internal wallet transfers with exchange rates
- Financial reports
- Role-based support chat system
- Swagger (OpenAPI 3) documentation

---

# 🚀 Tech Stack

- Python 3.12+
- Django
- Django REST Framework
- Simple JWT
- drf-spectacular (Swagger / OpenAPI 3)
- PostgreSQL / SQLite
- Clean service-layer architecture

---

# 📦 Project Structure

```
accounts/      → Authentication & OTP
wallets/       → Wallet & Transfers
finance/       → Income, Expense, Categories, Reports
support/       → User/Admin support system
core/          → Shared services (currency conversion, etc.)
```

Architecture pattern:

```
ViewSet → Serializer → Service Layer → Model
```

Business logic is isolated inside `services.py`.

---

# 🔐 Authentication

- Custom user model (phone-based login)
- OTP verification
- JWT (access + refresh tokens)

Login endpoint:

```
POST /api/auth/login/
```

Authorization header:

```
Authorization: Bearer <access_token>
```

---

# 🏦 Wallets API

| Method | Endpoint             | Description              |
| ------ | -------------------- | ------------------------ |
| GET    | `/api/wallets/`      | List user wallets        |
| POST   | `/api/wallets/`      | Create wallet            |
| PATCH  | `/api/wallets/{id}/` | Update wallet name       |
| DELETE | `/api/wallets/{id}/` | Delete wallet            |
| POST   | `/api/transfers/`    | Transfer between wallets |

Transfers are:

- Atomic
- Exchange-rate aware
- Balance validated

---

# 💵 Finance API

## Categories

```
GET    /api/categories/
POST   /api/categories/
```

## Income

```
GET    /api/incomes/
POST   /api/incomes/
```

## Expense

```
GET    /api/expenses/
POST   /api/expenses/
```

- Wallet balance updates automatically
- Expense prevents insufficient balance
- Multi-currency conversion supported

---

# 📊 Reports

```
GET /api/reports/?period=monthly&currency=USD
```

Supported periods:

- daily
- weekly
- monthly

Example response:

```json
{
  "income_total": 1000.0,
  "expense_total": 200.0,
  "net": 800.0,
  "currency": "USD"
}
```

---

# 💬 Support System

## User Endpoints

```
GET  /api/support/my/
POST /api/support/my/
```

## Admin Endpoints

```
GET  /api/support/admin/conversations/
POST /api/support/admin/conversations/{id}/reply/
```

Features:

- One conversation per user
- Role-based access
- Message ordering
- Auto-updated timestamps

---

# 📘 API Documentation

Swagger UI:

```
/api/docs/
```

OpenAPI Schema:

```
/api/schema/
```

Redoc:

```
/api/redoc/
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone <repo_url>
cd money-tracker-api
```

## 2️⃣ Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate         # Windows
```

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

## 4️⃣ Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

## 5️⃣ Create Superuser

```bash
python manage.py createsuperuser
```

## 6️⃣ Run Server

```bash
python manage.py runserver
```

---

# 🧠 Architectural Highlights

- Custom `AUTH_USER_MODEL`
- Service-layer financial logic
- Atomic balance updates
- Query isolation per user
- JWT-based stateless API
- Role-based support system
- OpenAPI 3 documentation
- Clean separation of concerns

---

# 🔒 Security Features

- JWT authentication
- Permission-based access control
- User-scoped querysets
- Atomic DB transactions
- Wallet ownership validation
- Balance integrity enforcement

---

# 📈 Future Enhancements

- Real-time support chat (Django Channels)
- Pagination & filtering
- Soft delete
- Stripe integration
- Audit logging
- Docker support
- CI/CD pipeline
- API versioning

---

# 📄 License

MIT License (or specify your license)

---

# 👨‍💻 Author

Built as a full-featured financial backend system using Django REST Framework.
