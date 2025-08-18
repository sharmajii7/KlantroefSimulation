# 🎬 Media Platform Backend (FastAPI)

This project is a backend service for a media platform where admin users can **upload media files, generate secure streaming links, and track detailed analytics of media views**.

Built with **FastAPI** + **SQLModel (SQLAlchemy)** + **JWT Authentication**.  
Includes **Redis caching, rate limiting, automated testing, and Docker support**.

---

## 🚀 Features

- 🔑 Admin authentication with JWT
- 📂 Upload and manage media (video/audio)
- 🔒 Secure streaming links (HMAC-signed, expiring)
- 👀 Media view logging (IP + timestamp)
- 📊 Analytics API (total views, unique IPs, daily breakdown)
- ⚡ Redis caching for analytics
- 🛡️ Rate limiting to prevent abuse
- 🧪 Automated tests with PyTest
- 🐳 Dockerized with Redis
- ⚙️ Configurable via `.env`

---

## 📂 Project Structure

```

app/
├── **init**.py
├── main.py # FastAPI entry point
├── config.py # Config & environment variables
├── database.py # DB engine & session
├── models.py # SQLModel models
├── schemas.py # Pydantic schemas
├── auth_utils.py # JWT + password hashing
├── link_utils.py # HMAC-based signed URLs
├── routes/
│ ├── auth_routes.py # Auth routes (signup/login)
│ ├── media_routes.py # Media CRUD, uploads, analytics
│ └── stream_routes.py # Secure streaming
tests/
├── test_auth.py # Authentication tests
├── test_media.py # Media + analytics tests
uploads/ # Uploaded media files
.env.example
Dockerfile
docker-compose.yml

```

---

## 🛠️ Setup & Installation

### 1️⃣ Clone this repo:

```bash
git clone https://github.com/sharmajii7/KlantroefSimulation.git
cd KlantroefSimulation
```

### 2️⃣ Create virtual environment & install dependencies:

```bash
python -m venv venv
source venv/bin/activate     # Linux/Mac
venv\Scripts\activate        # Windows

pip install -r requirements.txt
```

### 3️⃣ Set environment variables (`.env` or system envs):

```
DATABASE_URL=sqlite:///./app.db
JWT_SECRET=supersecret
LINK_SIGNING_SECRET=streamsecret
REDIS_URL=redis://localhost:6379
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 4️⃣ Run the server:

```bash
uvicorn app.main:app --reload
```

App will be available at:
👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) (Swagger UI)

---

## 🧪 Running Tests

Run unit tests with **PyTest**:

```bash
pytest -v
```

### Example: `test_auth.py`

- ✅ Signup a new user
- ✅ Handle duplicate signup (returns `409 Conflict`)
- ✅ Login with JWT

---

## 📬 Testing with Postman

You can test all APIs in **Postman**:

1. **Signup**

   ```http
   POST /auth/signup
   {
     "email": "admin@example.com",
     "password": "StrongPass123"
   }
   ```

2. **Login**

   ```http
   POST /auth/login
   Form-Data:
     username=admin@example.com
     password=StrongPass123
   ```

   Response includes a **JWT token**.

3. **Add Media**

   ```http
   POST /media
   Authorization: Bearer <JWT>
   {
     "title": "My Video",
     "type": "video",
     "file_url": "http://127.0.0.1:8000/uploads/my_video.mp4"
   }
   ```

4. **Log Media View** (rate-limited)

   ```http
   POST /media/{id}/view
   Authorization: Bearer <JWT>
   ```

5. **Get Analytics** (cached with Redis)

   ```http
   GET /media/{id}/analytics
   Authorization: Bearer <JWT>
   ```

6. **Generate Secure Stream URL**

   ```http
   GET /media/{id}/stream-url
   Authorization: Bearer <JWT>
   ```

---

## 🐳 Docker Setup

Build & run with Docker:

```bash
docker-compose up --build
```

This will start:

- FastAPI backend (port `8000`)
- Redis (for caching + rate limiting)

---

## 📊 Example Analytics Response

```json
{
  "total_views": 174,
  "unique_ips": 122,
  "views_per_day": {
    "2025-08-01": 34,
    "2025-08-02": 56
  }
}
```

---

✅ With this backend, you can:

- Upload and manage media files
- Track **who watches, when, and from where**
- Generate **secure streaming links**
- Build dashboards with **real-time analytics**

---
