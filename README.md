# Micotech Backend API (MicoHood Assessment)

This project is a backend API built with FastAPI and PostgreSQL to support a hyperlocal community platform similar to the MicoHood application. It focuses on core social features such as user authentication, posting, likes, and location-based filtering.

---

## Features

* User authentication (signup and login using JWT)
* Create and retrieve posts
* Like and unlike posts
* Filter posts by location (e.g., Yaba, Lekki)
* Pagination support
* Input validation and proper error handling
* Structured backend architecture

---

## Tech Stack

* Backend Framework: FastAPI
* Database: PostgreSQL
* ORM: SQLAlchemy
* Authentication: JWT (python-jose)
* Password Hashing: Passlib (bcrypt)
* Server: Uvicorn

---

## Project Structure

```
app/
 ├── main.py
 ├── core/
 │    ├── config.py
 │    ├── security.py
 ├── db/
 │    ├── session.py
 │    ├── base.py
 │    ├── deps.py
 ├── models/
 │    ├── user.py
 │    ├── post.py
 │    ├── like.py
 ├── schemas/
 │    ├── user.py
 │    ├── post.py
 ├── routes/
 │    ├── auth.py
 │    ├── posts.py
 │    ├── likes.py
 ├── services/
 │    ├── auth_service.py
 │    ├── post_service.py
 │    ├── like_service.py
```

---

## Setup Instructions

### 1. Clone the Repository

```
git clone <your-repo-link>
cd <project-folder>
```

---

### 2. Create a Virtual Environment

```
python -m venv venv
source venv/bin/activate
```

On Windows:

```
venv\Scripts\activate
```

---

### 3. Install Dependencies

```
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables

Create a `.env` file in the root directory and add:

```
DATABASE_URL=postgresql://username:password@localhost:5432/micotech_db
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

---

### 5. Set Up the Database

Create a PostgreSQL database named `micotech_db` and update the connection details in your `.env` file.

---

### 6. Run the Application

```
uvicorn app.main:app --reload
```

---

## API Documentation

Once the server is running, you can access the interactive API docs at:

http://127.0.0.1:8000/docs

Alternative documentation is available at:

http://127.0.0.1:8000/redoc

---

## API Endpoints

### Authentication

POST /auth/signup
POST /auth/login

---

### Posts

POST /posts
GET /posts
GET /posts?location=Yaba
GET /posts?page=1&limit=10

---

### Likes

POST /posts/{post_id}/like
DELETE /posts/{post_id}/like

---

## Example Request

Create a post:

```
POST /posts
```

```
{
  "content": "Biogas is the future of clean energy",
  "location": "Yaba"
}
```

---

## Error Handling

The API returns appropriate HTTP status codes for different scenarios. Input validation is handled using Pydantic schemas, and database constraints are used to prevent issues such as duplicate likes.

---

## Deployment

The application can be deployed using platforms like Render or Railway. This typically involves pushing the project to GitHub, creating a PostgreSQL database on the hosting platform, setting environment variables, and deploying the service.

---

## Possible Improvements

* Rate limiting for API requests
* Unit and integration testing
* More advanced location filtering using coordinates
* Performance optimizations such as caching

---

## Author

Backend Developer Assessment Submission for Micotech Global Solutions by Godswill.
