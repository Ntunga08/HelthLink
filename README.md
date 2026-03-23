# HealthLink - Digital Health Platform Backend 🏥

Complete FastAPI backend powered by Supabase PostgreSQL for managing patient records, medical files, and healthcare workflows.

## 🚀 Quick Start

### 1. Update Password
```bash
# Edit .env and replace YOUR-PASSWORD with your Supabase password
nano .env
```

### 2. Install & Setup
```bash
pip install -r requirements.txt
python test_supabase_connection.py
python setup_supabase.py
```

### 3. Run Server
```bash
uvicorn app.main:app --reload
```

Visit: http://localhost:8000/docs

## ✨ Features

- ✅ JWT Authentication with bcrypt password hashing
- ✅ Role-Based Access Control (Patient/Doctor)
- ✅ Patient Profile Management
- ✅ Medical Records with Blockchain-Ready Hashing
- ✅ File Upload Support (PDF, Images, DICOM)
- ✅ Supabase PostgreSQL Database
- ✅ Connection Pooling & Auto-Reconnect
- ✅ Comprehensive API Documentation

## 🔧 Configuration

Your Supabase credentials (in `.env`):
```
SUPABASE_URL=https://skecgifnggdabklooyhu.supabase.co
SUPABASE_KEY=sb_publishable_K2Fret5fATPMFBfRRsPuFA_YYtAxUG_
DATABASE_URL=postgresql://postgres:PASSWORD@db.skecgifnggdabklooyhu.supabase.co:5432/postgres
```

## 📚 Documentation

- **[START_HERE.md](START_HERE.md)** - Quick start guide
- **[SUPABASE_QUICKSTART.md](SUPABASE_QUICKSTART.md)** - 2-minute setup
- **[SUPABASE_SETUP.md](SUPABASE_SETUP.md)** - Complete guide
- **[GET_PASSWORD.md](GET_PASSWORD.md)** - Get Supabase password
- **[API_EXAMPLES.md](API_EXAMPLES.md)** - API usage examples

## 🎯 API Endpoints

### Authentication
- `POST /auth/register` - Register user
- `POST /auth/login` - Login and get JWT token
- `GET /auth/me` - Get current user info

### Patient Profiles
- `GET /profiles/{user_id}` - Get patient profile
- `PUT /profiles/{user_id}` - Update patient profile

### Medical Records
- `POST /records` - Create medical record (doctors only)
- `GET /records/{patient_id}` - Get patient records

### Files
- `POST /files/upload` - Upload medical file

## 🏗️ Project Structure

```
healthlink/
├── app/
│   ├── main.py              # FastAPI application
│   ├── config.py            # Supabase configuration
│   ├── database.py          # Database connection
│   ├── models/              # SQLAlchemy models
│   ├── schemas/             # Pydantic schemas
│   ├── routes/              # API endpoints
│   └── utils/               # Security & dependencies
├── test_supabase_connection.py
├── setup_supabase.py
└── requirements.txt
```

## 🔒 Security

- Password hashing with bcrypt
- JWT token authentication
- Role-based authorization
- SSL/TLS encryption
- Input validation
- Environment-based secrets

## 🐳 Docker Deployment

```bash
docker-compose up -d
```

## 📊 Database Tables

- **users** - Authentication & roles
- **patient_profiles** - Patient information
- **medical_records** - Medical records with blockchain hashing
- **medical_files** - File metadata

## 🆘 Troubleshooting

### Connection Failed?
```bash
python test_supabase_connection.py
```

### Tables Not Created?
```bash
python setup_supabase.py
```

## 📞 Support

- API Docs: http://localhost:8000/docs
- Supabase Dashboard: https://supabase.com/dashboard
- Test Connection: `python test_supabase_connection.py`

---

**Status**: ✅ Production Ready with Supabase

Built with FastAPI, SQLAlchemy, and Supabase PostgreSQL
