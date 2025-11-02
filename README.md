# Sweet-Shop-Management-System
Sweet Shop Management System — a full-stack app with authentication, sweet inventory management, and purchase/restock functionality — using Test-Driven Development (TDD) and modern dev practices.

# 🍬 Sweet Shop Management System

A full-stack web application for managing a sweet shop — including user authentication, admin dashboard, and sweet inventory management.

Built with **FastAPI** (Python) for the backend and **React + Vite** for the frontend.

---

## 🚀 Features

- 👤 User Registration & Login (JWT-based authentication)
- 🔒 Role-based Access Control (Admin & Customer)
- 🧁 Add / Edit / Delete sweets (Admin only)
- 📦 SQLite Database Integration
- ⚡ Real-time API communication using Axios
- 🌐 CORS-enabled Backend–Frontend integration
- 🧱 Organized modular architecture (routers, models, schemas)

---

## 🏗️ Project Structure
sweetshop/
│
├── backend/
│ ├── app/
│ │ ├── init.py
│ │ ├── main.py
│ │ ├── models.py
│ │ ├── database.py
│ │ ├── schemas.py
│ │ ├── auth.py
│ │ └── routers/
│ │ ├── auth_router.py
│ │ └── sweets_router.py
│ ├── sweetshop.db
│ └── requirements.txt
│
└── frontend/
├── src/
│ ├── App.jsx
│ ├── main.jsx
│ ├── api.js
│ ├── pages/
│ │ ├── Login.jsx
│ │ ├── Register.jsx
│ │ └── Dashboard.jsx
│ └── components/
├── package.json
└── vite.config.js


---

## ⚙️ Installation & Setup

### 🖥️ 1. Clone the repository
```bash
git clone https://github.com/<your-username>/sweetshop.git
cd sweetshop
```

2. Backend Setup (FastAPI)
cd backend
python -m venv venv
venv\Scripts\activate    # On Windows
# source venv/bin/activate  # On Mac/Linux

Install dependencies
pip install fastapi uvicorn sqlalchemy passlib[bcrypt] python-jose email-validator

un the FastAPI server
uvicorn app.main:app --reload


Backend runs at http://127.0.0.1:8000

Swagger Docs: http://127.0.0.1:8000/docs

💻 3. Frontend Setup (React + Vite)

Open a new terminal:

cd frontend
npm install
npm run dev

Frontend runs at http://localhost:5173

🧁 Example Credentials

After registering via Swagger or the frontend:
Email: admin@gmail.com
Password: Admin@123

Then login to access the dashboard.

# My AI Usage

I used ChatGPT to scaffold the initial project structure, generate authentication code (JWT usage), create API endpoints, and draft front-end components. Specifically:
- Used ChatGPT to generate FastAPI endpoints for auth and sweets management.
- Used ChatGPT for SQLAlchemy models and Pydantic schemas.
- Used ChatGPT to generate unit test templates (pytest) demonstrating TDD workflow.

I manually reviewed and adjusted the generated code for security and correctness (added password hashing, JWT token creation, role checks). I prepared tests and fixed issues that arose during local testing.

Co-authored commits (example):
git commit -m "feat: implement sweet API and auth

Used ChatGPT to scaffold FastAPI endpoints and tests.

Co-authored-by: ChatGPT <AI@users.noreply.github.com>"
