# Media Platform Backend (FastAPI)

This project is a backend service for a media platform where admin users can upload media files and generate secure, time-limited streaming links.

Built with **FastAPI** + **SQLAlchemy** + **JWT Authentication**.

---

## 🚀 Features

- Admin authentication (signup & login) with JWT
- Upload and manage media assets (video/audio)
- Secure streaming links (10-minute expiry)
- Media view logs with IP tracking
- Structured modular FastAPI project layout

---

## 📂 Project Structure

```
app/
├── **init**.py
├── main.py # FastAPI entry point
├── database.py # DB engine & session
├── models.py # SQLAlchemy models
├── schemas.py # Pydantic schemas
├── auth.py # Auth routes (signup/login)
├── media.py # Media upload & streaming
├── utils.py # JWT + password hashing
uploads/ # Uploaded media files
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

4. Set environment variables (or use defaults in code):

   - `DATABASE_URL` → your DB connection string (default: SQLite `sqlite:///./media.db`)
   - `SECRET_KEY` → any random string for JWT signing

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
{
  "email": "admin@example.com",
  "password": "StrongPass123"
}
```

Response includes a JWT token.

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

### Get Secure Stream URL

```http
GET /media/{id}/stream-url
Authorization: Bearer <your_jwt>
```
