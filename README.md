# Media Platform Backend (FastAPI)

This project is a backend service for a media platform where admin users can upload media files, generate secure streaming links, and track detailed analytics of media views.

Built with **FastAPI** + **SQLModel (SQLAlchemy)** + **JWT Authentication**.

---

## 🚀 Features

- ✅ Admin authentication (signup & login) with JWT
- ✅ Upload and manage media assets (video/audio)
- ✅ Secure, signed streaming links (10-minute expiry)
- ✅ Log media views (IP + timestamp)
- ✅ Analytics dashboard APIs:

  - Total views
  - Unique IPs
  - Views per day

---

## 📂 Project Structure

```
app/
├── __init__.py
├── main.py              # FastAPI entry point
├── config.py            # Config & environment variables
├── database.py          # DB engine & session
├── models.py            # SQLModel models
├── schemas.py           # Pydantic schemas
├── auth_utils.py        # JWT + password hashing
├── link_utils.py        # HMAC-based signed URLs
├── routes/
│   ├── auth_routes.py   # Auth routes (signup/login)
│   ├── media_routes.py  # Media CRUD, uploads, analytics
│   └── stream_routes.py # Secure streaming
uploads/                 # Uploaded media files
```

---

## 🛠️ Setup & Installation

1. Clone this repo:

   ```bash
   git clone https://github.com/sharmajii7/KlantroefSimulation.git
   cd KlantroefSimulation
   ```

2. Create a virtual environment and activate it:

   ```bash
   python -m venv venv
   source venv/bin/activate     # Linux/Mac
   venv\Scripts\activate        # Windows
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Set environment variables (or use defaults in `config.py`):

   - `DATABASE_URL` → your DB connection string (default: SQLite `sqlite:///app.db`)
   - `JWT_SECRET` → secret for JWT signing
   - `LINK_SIGNING_SECRET` → secret for streaming links

5. Run the server:

   ```bash
   uvicorn app.main:app --reload
   ```

6. Open interactive docs:

   - Swagger UI → [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🔑 Example Usage

### Signup

```http
POST /auth/signup
{
  "email": "admin@example.com",
  "password": "StrongPass123"
}
```

### Login

```http
POST /auth/login
Form-Data:
  username=admin@example.com
  password=StrongPass123
```

Response includes a JWT token.

---

### Add Media

```http
POST /media
Authorization: Bearer <your_jwt>
{
  "title": "My Video",
  "type": "video",
  "file_url": "http://127.0.0.1:8000/uploads/my_video.mp4"
}
```

---

### Log a Media View

```http
POST /media/{id}/view
Authorization: Bearer <your_jwt>
```

Response:

```json
{ "message": "View logged" }
```

---

### Get Media Analytics

```http
GET /media/{id}/analytics
Authorization: Bearer <your_jwt>
```

Example Response:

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

### Get Secure Stream URL

```http
GET /media/{id}/stream-url
Authorization: Bearer <your_jwt>
```

Response:

```json
{
  "url": "http://127.0.0.1:8000/stream?m=1&exp=1692273927&sig=abcd1234...",
  "expires_at": "2025-08-17T14:20:13.582Z"
}
```

---

✅ With this backend, you can:

- Upload media
- Track **who watches, when, and from where**
- Generate secure streaming links
- Build dashboards for **analytics**

---
